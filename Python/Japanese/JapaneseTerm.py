from Japanese.EnglishJapaneseTranslation import EnglishJapaneseTranslation
from Japanese.WordType import WordType
import Japanese.kysplitter as kysplitter
from Japanese.romajiToHiragana import romajiToHiragana, romajiToKatakana
from Helper import *

# from jamdict import Jamdict
# jam = Jamdict(r"E:\Coding\KaraokeMaker\jamdict.db")
# result = jam.lookup('食べ%る')


class JapaneseTerm:
    """This is a single Japanese word with extra information like color."""

    def __init__(self, translation: EnglishJapaneseTranslation):
        self.translation = translation
        self.romaji = translation.japanese
        self.words = [remove_nonletters(split) for split in self.romaji.split(" ")]
        self.syllables = translation.japanese_syllables
        self.syllable_count = translation.japanese_syllable_count

        translation.term = self

    # def get_translations(self, romaji):
    #     """ Get all possible translations for the given romaji. """
    #     entries = []

    #     # Hiragana
    #     result = jam.lookup(romajiToHiragana(romaji))
    #     entries.extend(result.entries)

    #     if len(entries) == 0:
    #         # Katakana
    #         result = jam.lookup(romajiToKatakana(romaji))
    #         entries.extend(result.entries)

    #     translations = []
    #     for entry in entries:
    #         for sense in entry.senses:
    #             translations.extend([gloss.text for gloss in sense.gloss])

    #     return translations

    # def has_meanining(self, english_word):
    #     """ Return true if the english word is one of the possible translations. """
    #     return english_word in self.translations

    def __str__(self) -> str:
        return self.romaji

    def __repr__(self) -> str:
        return str(self)
