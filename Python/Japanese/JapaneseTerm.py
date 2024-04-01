from Japanese.EnglishJapaneseTranslation import EnglishJapaneseTranslation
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

    def __str__(self) -> str:
        return self.romaji

    def __repr__(self) -> str:
        return str(self)
