from ColorType import ColorType
from Japanese.JapaneseTerm import JapaneseTerm
from Japanese.EnglishJapaneseTranslation import *
from Helper import *
from ColorHelper import *
import json
from Gui.color_by_word import *
from logging import *
from Config import *
import itertools
from jamdict import *
from nltk.corpus import wordnet
from cihai.core import Cihai
import nltk

jam = Jamdict("jamdict.db")

# nltk.download("wordnet")


def get_semantic_distance(word1, word2):
    synsets1 = wordnet.synsets(word1)
    synsets2 = wordnet.synsets(word2)

    if synsets1 and synsets2:
        # Get the first synset of each word (most common meaning)
        synset1 = synsets1[0]
        synset2 = synsets2[0]

        # Calculate the semantic similarity between the two synsets
        distance = synset1.path_similarity(synset2)

        return distance
    else:
        return None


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
        self.add_missing_translations(romaji, translations)

        self.romaji = romaji
        self.english = english
        self.translations = translations

        if romaji and english and not translations:
            japanese_words = self.romaji.split()
            english_words = self.english.split()

            # "Found nothing"
            for japanese_word in english_words:
                result = jam.lookup(japanese_word)
                pass

            particles = ["no", "wa"]

            for japanese_word in japanese_words:

                # Skip particles
                if japanese_word in particles:
                    continue

                result = jam.lookup(japanese_word)

                glosses = [
                    gloss
                    for name in result.entries
                    for sense in name.senses
                    for gloss in sense.gloss
                ]

                if glosses:
                    info(
                        f"{japanese_word}: "
                        + join_list(glosses, "\n", lambda sense: str(sense))
                    )

                    distance_by_english_word = {}

                    # Calculate the semantic distance to the current english word
                    for gloss in glosses:
                        for english_word in english_words:
                            distance = get_semantic_distance(gloss.text, english_word)
                            if distance:
                                distance_by_english_word[english_word] = distance

                    if distance_by_english_word:
                        # Get the closest distance
                        closest_english_word = min(
                            distance_by_english_word,
                            key=distance_by_english_word.get,
                        )
                        closest_distance = distance_by_english_word[
                            closest_english_word
                        ]
                        info(f"{japanese_word} - {english_word} ({closest_distance})")
                        if closest_distance > 0.1:
                            pass

            info("Need to add translations by hand")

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

    def add_missing_translations(
        self, romaji, translations: list[EnglishJapaneseTranslation]
    ):
        """Add missing translations (with no actual english translation), especially for particles."""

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
        return self.romaji


def save_verses_to_json(verses: list[BilingualVerse], filepath: str):
    """Save verses a json file"""
    with open(filepath, "w") as file:
        json.dump([verse.to_json_dict() for verse in verses], file, indent=4)


@staticmethod
def load_verses_from_json(filepath: str, config: Config):
    """Load verses from a json file."""
    with open(filepath, "r", encoding="utf-8") as file:
        verse_entries = json.load(file)

    if config.max_verse_count >= 1:
        verse_entries = verse_entries[: config.max_verse_count]

    verses = []

    # This will be filled
    translations_missing_a_color: list[EnglishJapaneseTranslation] = []

    for verse_entry in verse_entries:
        japanese: str = verse_entry["japanese"] if "japanese" in verse_entry else ""
        english: str = verse_entry["english"] if "english" in verse_entry else ""

        if japanese.startswith("[Saikou"):
            pass

        translation_entries = (
            verse_entry["translations"] if "translations" in verse_entry else []
        )
        # Remove empty tranlation entries
        translation_entries = list(
            filter(lambda entry: entry[0] and entry[1], translation_entries)
        )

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

        verse = BilingualVerse(
            japanese,
            english,
            translations,
            0,
            translations_missing_a_color,
        )
        verses.append(verse)

    # if len(translations_missing_a_color) > 0:
    #     info("\n⚠ Please extend the color_by_word dictionary.\nCopy this text:")
    #     for translation in translations_missing_a_color:
    #         print('    "' + translation.japanese + '": Gray, # ' + translation.english)

    return verses
