from ColorType import ColorType
from Japanese.JapaneseTerm import JapaneseTerm
from Japanese.EnglishJapaneseTranslation import *
from Helper import *
from ColorHelper import *
from os import rename
import json
from Gui.color_by_word import *
from logging import *
from Config import *
from jamdict import Jamdict
import nltk
from nltk.corpus import stopwords
from Japanese.WordDistance import WordDistance
from RomajiToHiragana import romajiToJapanese
from Stopwatch import Stopwatch
import re

# This may be neccessary if wordnet is not downloaded on this device
# if True:
#     nltk.download("stopwords")
#     nltk.download("wordnet")

jam = Jamdict("jamdict.db")  # pip install --upgrade jamdict jamdict-data
stopwords = stopwords.words("english")
particles = ["no", "wa"]

lemmatizer = nltk.WordNetLemmatizer()


def remove_text_starting_with(text, starting_with=" ("):
    """Removes text after occurence of text."""
    return text.split(starting_with)[0] if starting_with in text else text


def get_english_meanings(romaji_word, remove_explanation=True):
    """Get the english meanings of the japanese word given in romaji."""
    kana = romajiToJapanese(romaji_word)

    result = jam.lookup(kana)

    meanings = [
        gloss.text
        for name in result.entries
        for sense in name.senses
        for gloss in sense.gloss
    ]

    if remove_explanation:
        shortened_meanings = [
            remove_text_starting_with(meaning) for meaning in meanings
        ]
        return shortened_meanings
    else:
        return meanings


def generate_ai_translations(
    romaji: str, english: str, similarity_treshold=0.3
) -> list[EnglishJapaneseTranslation]:
    """Generates translation objects that link words of Japanese/Romaji with words in English by using semantic similarity."""
    if not romaji or not english:
        return []

    translations = []

    romaji_words = remove_nonletters(romaji).split()

    # Skip particles
    romaji_words = [word for word in romaji_words if word not in particles]
    # english_words = remove_nonletters(self.english).split()
    # english_words = [lemmatizer.lemmatize(word) for word in english_words]

    # Skip stopwords
    # english_words = [it for it in english_words if it not in stopwords]

    for romaji_word in romaji_words:

        # Get english meanings of romaji word
        meanings = get_english_meanings(romaji_word)
        # meanings = [lemmatizer.lemmatize(meaning) for meaning in meanings]
        # if meanings:
        #     info(
        #         f"{romaji_word} has these meanings:\n- "
        #         + join_list(meanings, "\n- ", lambda sense: str(sense))
        #     )
        watch = Stopwatch()
        if romaji_word == "kimi":
            pass
        distance = WordDistance.get_closest_word_distance(meanings, english)
        # watch.info(f"TIME needed: {romaji}")
        english_term = "UNDEFINED"
        if distance:
            if distance.similarity > similarity_treshold:
                english_term = distance.other_term
            else:
                # Adding placeholder translation
                # info(f"Not similar enough: {distance}")
                english_term = f"MEANINGS: {join_string(meanings)}"
        else:
            english_term = "NO_MATCH"
        translation = EnglishJapaneseTranslation(romaji_word, english_term)
        translations.append(translation)
        info(f"New translation: {translation} ({distance})")
    return translations


class BilingualVerse:
    """A verse of a Japanese song including the English translation."""

    def __init__(
        self,
        romaji: str,
        english: str,
        translations: list[EnglishJapaneseTranslation],
        longer_fade_out_seconds=0,
        translations_missing_a_color: list[EnglishJapaneseTranslation] = None,
    ):
        self.add_empty_translations(romaji, translations)

        self.romaji = romaji
        self.english = english
        self.translations = translations

        # # Automatically add translations
        # if romaji and english and not translations:
        #     info(f"Adding translations automatically: {romaji} - {english}")
        #     translations = BilingualVerse.generate_translations(romaji, english)

        self.longer_fade_out_seconds = longer_fade_out_seconds

        self.japanese_syllables: list[str] = sum(
            (translation.japanese_syllables for translation in translations), []
        )
        self.japanese_syllable_count = len(self.japanese_syllables)

        # self.remove_nonletters(word) for word in romaji.split(' ')]
        self.terms: list[JapaneseTerm] = [
            JapaneseTerm(translation) for translation in translations
        ]
        self.word_count = len(self.terms)
        self.japanese_words: list[str] = sum((term.words for term in self.terms), [])

        splits = english.split(" ")
        self.english_words: list[str] = [remove_nonletters(split) for split in splits]
        self.english_word_count = len(self.english_words)
        self.japanese_word_count = len(self.japanese_words)

        self.japanese_syllables: list[str] = []
        for translation in translations:
            self.japanese_syllables.extend(translation.japanese_syllables)

        # Create indices of english words and japanese syllables
        for translation in translations:
            translation.set_indices(
                self.english_words, self.japanese_words, self.japanese_syllables
            )

        # Get colors used in verse

        def change_second_translations_color_when_too_close(
            translation1: EnglishJapaneseTranslation,
            translation2: EnglishJapaneseTranslation,
        ):
            """Get color distance between translations and may change color of translation2"""

            if translation2.color_type == ColorType.Particle:
                return

            # Check how close the colors are using euclidean distance
            distance = get_euclidean_color_distance(
                translation1.color, translation2.color
            )
            if distance == 0:
                # Particles are allowed to have same colors on multiple elements
                if translation2.color not in TranslationColors:
                    # Add translations without color to the list
                    japanese_words = [
                        it.japanese for it in translations_missing_a_color
                    ]
                    if translation2.japanese not in japanese_words:
                        translations_missing_a_color.append(translation2)
                    return
                else:
                    # Use another color than these
                    used_colors = [it.color for it in translations]

                    # Get current index
                    index = TranslationColors.index(translation2.color)

                    # Use another color until a fitting one is found
                    while translation2.color in used_colors:
                        index = (index + 1) % len(TranslationColors)
                        translation2.color = TranslationColors[index]

                    info(
                        f"{self.romaji}: Color distance was too low. Another color has been set."
                    )

        for_each_combination(
            translations, change_second_translations_color_when_too_close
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
        translation = EnglishJapaneseTranslation(
            japanese_word,
            english_word,
            english_word_indices,
            japanese_word_indices,
        )
        translations.append(translation)

    return translations


@staticmethod
def load_verses_from_json(filepath: str, add_translations, config: Config):
    """Load verses from a json file."""
    with open(filepath, "r", encoding="utf-8") as file:
        verse_entries = json.load(file)

    if config:
        if config.starting_verse_index > 0:
            verse_entries = verse_entries[config.starting_verse_index :]

        if config.max_verse_count >= 1:
            verse_entries = verse_entries[: config.max_verse_count]

    verses = []

    # This will be filled
    translations_missing_a_color: list[EnglishJapaneseTranslation] = []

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

        # # Remove empty tranlation entries
        # translation_entries = (
        #     list(filter(lambda entry: entry[0] and entry[1], translation_entries))
        #     if translation_entries
        #     else []
        # )

        translations = create_translations_from_entries(translation_entries)

        # Automatically add translations where they are missing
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
            translations_missing_a_color,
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
