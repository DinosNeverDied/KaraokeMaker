from JapaneseTerm import JapaneseTerm
from Translation import Translation
from Helper import *
from ColorHelper import *

def find_substring_indices(longer_sentence, substring):
    indices = []
    start = 0

    while True:
        try:
            start = longer_sentence.index(substring[0], start)
        except ValueError:
            break

        if longer_sentence[start:start+len(substring)] == substring:
            end = start + len(substring) - 1
            indices.extend(range(start, end + 1))

        start += 1

    return indices

def str2(float):
    return str(round(float, 2))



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

        # Automatically create indexes for translations
        for translation in translations:
            if translation.english != "" and translation.indexes_in_english_sentence == None:
                if translation.english_word_count >= 1:
                    translation.indexes_in_english_sentence = find_substring_indices(
                        self.english_words, translation.english_words)
                    print("Set " + str(translation) + ": " +
                          ' '.join(str(index) for index in [translation.indexes_in_english_sentence]))
                    
        colors = [translation.color for translation in translations]

        def check_distance(col1, col2):
            distance = get_perceived_color_distance(col1, col2)
            if distance < 0.3:
                print(self.romaji,": Color distance too low!")
        for_each_distinct_pair(colors, check_distance)
