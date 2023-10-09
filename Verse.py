from JapaneseTerm import JapaneseTerm
from Translation import *
from Helper import *
from ColorHelper import *

class Verse:

    def __repr__(self) -> str:
        return self.romaji
    
    def __init__(self, romaji: str, english: str, translations: list[Translation], longer_fade_out_seconds = 0):
        self.romaji = romaji
        self.english = english
        self.translations = translations
        self.longer_fade_out_seconds = longer_fade_out_seconds
        
        self.syllables: list[str] = sum(
            (translation.japanese_syllables for translation in translations), [])
        self.syllable_count = len(self.syllables)

        # self.remove_nonletters(word) for word in romaji.split(' ')]
        self.terms: list[JapaneseTerm] = [
            JapaneseTerm(translation) for translation in translations]
        self.word_count = len(self.terms)
        self.japanese_words: list[str] = sum(
            (term.words for term in self.terms), [])

        splits = english.split(' ')
        self.english_words: list[str] = [
            remove_nonletters(split) for split in splits]
        self.english_word_count = len(self.english_words)
        self.japanese_word_count = len(self.japanese_words)

        self.japanese_syllables: list[str] = []
        for translation in translations:
            self.japanese_syllables.extend(translation.japanese_syllables)

        # Create indices of english words and japanese syllables
        for translation in translations:
            translation.set_indices(self.english_words, self.japanese_words, self.japanese_syllables)

        # Get colors used in verse

        def check_distance(translation1: Translation, translation2: Translation):
            distance = get_euclidean_color_distance(translation1.color, translation2.color)
            if distance == 0:
                # Use another color than these
                used_colors = [it.color for it in translations]

                # Get current index
                index = TranslationColors.index(translation2.color)

                # Increment index and get new color
                while translation2.color in used_colors:
                    index = (index + 1) % len(TranslationColors)
                    translation2.color = TranslationColors[index]

                print(self.romaji,": Color distance too low. Set another color.")

        for_each_distinct_pair(translations, check_distance)
        for_each_distinct_pair(translations, check_distance)
