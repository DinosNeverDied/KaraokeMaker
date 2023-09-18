from JapaneseTerm import JapaneseTerm
from Translation import Translation


class Verse:

    def __init__(self, romaji: str, english: str, translations: list[Translation]):
        # self.romaji = romaji
        self.english = english
        self.translations = translations

        # self.remove_nonletters(word) for word in romaji.split(' ')]
        self.terms: list[JapaneseTerm] = [
            JapaneseTerm(translation) for translation in translations]
        self.word_count = len(self.terms)
        self.japanese_words: list[str] = [term.words for term in self.terms]

        splits = english.split(' ')
        self.english_words = [split for split in splits]
        self.english_word_count = len(self.english_words)
