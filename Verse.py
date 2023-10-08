from JapaneseTerm import JapaneseTerm
from Translation import *
from Helper import *
from ColorHelper import *

class Verse:

    def __init__(self, romaji: str, english: str, translations: list[Translation]):
        self.romaji = romaji
        self.english = english
        self.translations = translations
        self.syllables = sum(
            (translation.syllables for translation in translations), [])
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

        # Automatically create indices of english word(s)
        print("Setting indices:")
        for translation in translations:
            translation.set_english_term_indices(self.english_words)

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
