from ColorType import ColorType
from Japanese.JapaneseTerm import JapaneseTerm
from Japanese.EnglishJapaneseTranslation import *
from Helper import *
from ColorHelper import *
import json
from Gui.Color import *
from logging import *
from Config import *
from Stopwatch import Stopwatch
from LanguageHelper import *


class BilingualVerse:
    """A verse of a Japanese song including the English translation."""

    def __init__(
        self,
        romaji: str,
        english: str,
        translations: list[EnglishJapaneseTranslation],
        longer_fade_out_seconds=0,
        add_empty_translations: bool = True,
    ):
        if add_empty_translations:
            self.add_empty_translations(romaji, translations)

        self.romaji = romaji
        self.kana = romajiToJapanese(romaji)

        self.english = english
        self.translations = translations

        self.longerFadeOutSeconds = longer_fade_out_seconds

        self.japaneseSyllables: list[str] = sum(
            (translation.japanese_syllables for translation in translations), []
        )
        self.japaneseSyllableCount = len(self.japaneseSyllables)

        self.terms: list[JapaneseTerm] = [
            JapaneseTerm(translation) for translation in translations
        ]
        self.word_count = len(self.terms)
        self.japaneseWords: list[str] = sum((term.words for term in self.terms), [])

        splits = english.split(" ")
        self.englishWords: list[str] = [
            remove_nonletters(split, ["'"]) for split in splits
        ]
        self.englishWordCount = len(self.englishWords)
        self.japaneseWordCount = len(self.japaneseWords)

        self.japaneseSyllables: list[str] = []
        for translation in translations:
            self.japaneseSyllables.extend(translation.japanese_syllables)

        # Create indices of english words and japanese syllables
        for translation in translations:
            translation.set_indices(
                self.englishWords, self.japaneseWords, self.japaneseSyllables
            )

    def to_json_dict(self):
        """Convert verse to a dictionary for serializing."""
        return {
            "japanese": self.romaji,
            "english": self.english,
            "translations": {
                t.japanese_punctuated: t.english_punctuated for t in self.translations
            },
        }

    def add_empty_translations(
        self, romaji, translations: list[EnglishJapaneseTranslation]
    ):
        """Add empty translations to the given list, i.e. translations that translate japanese into empty, e.g. for particles."""
        if len(translations) == 0:
            return

        # The translations that will be popped ony by more
        translations_to_pop = list(translations)
        # word_to_pop = list(translation.japanese_words_plain)
        offset = 0
        romaji_lettersonly = remove_nonletters(romaji, allowed_nonletters=["[", "]"])
        words = romaji_lettersonly.split()

        # Go from word to word
        translation = translations_to_pop.pop(0)
        for word in words:
            # Check if current translation has the word
            origin_word = (
                translation.japanese_words_plain[offset] if translation else None
            )
            if translation and origin_word == word:
                # word_to_pop.pop(0)
                offset += 1
                if offset >= len(translation.japanese_words_plain):
                    if translations_to_pop:
                        # Get the next translation
                        translation = translations_to_pop.pop(0)
                        offset = 0
                    else:
                        # There are no translations left but maybe there is one word left at the end
                        translation = None
            else:
                # If the word is not in the translation, add a new translation for the word
                index = (
                    translations.index(translation)
                    if translation
                    else len(translations)
                )
                new_translation = EnglishJapaneseTranslation(word, "")
                if any(it.japanese == new_translation.japanese for it in translations):
                    error(f"Translation already exists: {new_translation.japanese}")
                else:
                    translations.insert(index, new_translation)
                    info(f"Added missing translation: {new_translation}")
                offset = 0
                # offset += 1

        romaji_from_translations = " ".join([it.japanese_plain for it in translations])
        # assert(romaji_from_translations == romaji_lettersonly)

    def __repr__(self) -> str:
        return f"{self.romaji} / {self.english}"


def save_verses_to_json(verses: list[BilingualVerse], filepath: str):
    """Save verses a json file"""
    with open(filepath, "w") as file:
        json.dump([verse.to_json_dict() for verse in verses], file, indent=4)


def findColor(english, translations):
    """Find best color by comparing semantic distance from english term to the color palette."""
    colorByName = Colors.getColorsDict()

    similarityByColor = {
        name: WordDistance.get_semantic_similarity(english, name)
        for name in colorByName
    }

    similarColorNames = sorted(
        similarityByColor, key=similarityByColor.get, reverse=True
    )

    for name in similarColorNames:
        color = colorByName[name]
        if not any(translation.color == color for translation in translations):
            return color

    return Colors.Gray


def create_translations_from_entries(translation_entries):
    translations: list[EnglishJapaneseTranslation] = []

    # Go through translations in the json and create the translation objects
    for entry in translation_entries:

        japanese_word, english_word = entry[0], entry[1]

        if not japanese_word or not english_word:
            info("Translation with empty Japanese or English!")
            continue

        english_word_indices = entry[2] if len(entry) > 2 else []
        japanese_word_indices = entry[3] if len(entry) > 3 else []

        bestColor = findColor(english_word, translations)

        translation = EnglishJapaneseTranslation(
            japanese_word,
            english_word,
            english_word_indices,
            japanese_word_indices,
            color=bestColor,
        )
        translations.append(translation)

    return translations


@staticmethod
def loadVersesFromJson(filepath: str, add_translations, config: Config):
    """Load verses from a json file."""
    with open(filepath, "r", encoding="utf-8") as file:
        verse_entries = json.load(file)

    if config:
        if config.startingVerseIndex > 0:
            verse_entries = verse_entries[config.startingVerseIndex :]

        if config.maxVerseCount >= 1:
            verse_entries = verse_entries[: config.maxVerseCount]

    verses = []

    watch = Stopwatch()
    watch.info("Loading verses...")

    for verse_entry in verse_entries:
        japanese: str = json_get(verse_entry, "japanese", "")
        english: str = json_get(verse_entry, "english", "")
        translation_entries = json_get(verse_entry, "translations", [])

        # Remove empty tranlation entries
        for entry in list(translation_entries):
            if not entry[0] or not entry[1]:
                translation_entries.remove(entry)

        translations = create_translations_from_entries(translation_entries)

        # Automatically add translations (when missing) using AI
        if add_translations and not translations:
            info(f"Adding translations: {japanese} - {english}")
            new_translations = generate_ai_translations(japanese, english)

            new_translation_objects = [
                [
                    translations.japanese,
                    translations.english,
                ]
                for translations in new_translations
            ]

            json_set(verse_entry, "translations", new_translation_objects)

        verse = BilingualVerse(
            japanese,
            english,
            translations,
            0,
        )
        verses.append(verse)

        # watch.info(f"Verse: {verse.romaji}")

    # Save json with new translations added
    if add_translations:
        path = rename_path(filepath, r"<name>_with_translations<extension>")
        with open(path, "w", encoding="utf-8") as file:
            json.dump(verse_entries, file, indent=4)
            info(f"Saved new verses to: {path}")

    watch.info("Finished loading verses.")

    # if len(translations_missing_a_color) > 0:
    #     info("\n⚠ Please extend the color_by_word dictionary.\nCopy this text:")
    #     for translation in translations_missing_a_color:
    #         print('    "' + translation.japanese + '": Gray, # ' + translation.english)

    return verses
