
from WordType import WordType
from Helper import *


# Vibrant and natural-inspired colors
SunflowerYellow = (255, 195, 18)
LushGreen = (0, 170, 85)
TurquoiseBlue = (0, 150, 167)
CoralOrange = (255, 87, 51)
SeafoamGreen = (85, 214, 170)
RosePink = (255, 133, 148)
EarthBrown = (150, 75, 0)
LavenderPurple = (150, 111, 214)
SunsetRed = (255, 94, 77)
OceanBlue = (0, 56, 168)
MountainGray = (128, 128, 128)
LeafGreen = (74, 178, 72)
TropicalTeal = (0, 128, 128)
GoldenYellow = (255, 223, 0)
WarmCocoa = (139, 69, 19)


ColorByWordType = {
    WordType.Subject: SunflowerYellow,
    WordType.Object: LushGreen,
    WordType.Verb: TurquoiseBlue,
    WordType.Adjective: CoralOrange,
    WordType.Adverb: SeafoamGreen,
    WordType.Pronoun: RosePink,
    WordType.Preposition: EarthBrown,
    WordType.Conjunction: LavenderPurple,
    WordType.Articels: SunsetRed,
    WordType.Interjection: OceanBlue,
    WordType.Vocative: MountainGray,
    WordType.Fill: LeafGreen,
}


class Translation:
    def __init__(self, japanese: str, english: str, word_type: WordType):

        self.japanese_punctuated = japanese
        self.japanese = remove_nonletters(japanese)

        self.japanese_words = self.japanese_punctuated.split(' ')
        self.japanese_words_count = len(self.japanese_words)

        self.english = english

        self.word_type = word_type
        self.color = ColorByWordType[word_type]

        self.term = None

    def find_term_in_verse(self, verse):

        pass
        # for index in range(len(verse.japanese_words)):

        #     hit = True
        #     for added_index, word in enumerate(self.japanese_words):
        #         word_in_verse = verse.japanese_words[index + added_index]
        #         if word == word_in_verse:
        #             hit = True
        #         else:
        #             hit = False
        #             break

        #     if hit == True:
        #         terms = verse.japanese_terms[index:index +
        #                                      self.japanese_words_count]
        #         print(self.english, "->",
        #               ' '.join([term.romaji for term in terms]), terms[0].color)
        #         return terms[0]

        # return None

    def __str__(self) -> str:
        return self.japanese_punctuated, "→", self.english
