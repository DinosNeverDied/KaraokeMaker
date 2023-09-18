from JapaneseTerm import JapaneseTerm
from Translation import Translation


class Verse:

    def __init__(self, romaji: str, english: str, translations: list[Translation]):
        self.romaji = romaji
        self.english = english
        self.translations = translations

        self.japanese_words: list[str] = [
            self.remove_nonletters(word) for word in romaji.split(' ')]
        self.japanese_terms: list[JapaneseTerm] = [
            JapaneseTerm(split) for split in self.japanese_words]
        self.word_count = len(self.japanese_terms)

        splits = english.split(' ')
        self.english_words = [split for split in splits]
        self.english_word_count = len(self.english_words)

    def remove_nonletters(self, text):
        return ''.join(char for char in text if char.isalpha())
