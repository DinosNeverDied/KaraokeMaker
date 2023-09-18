
from WordType import WordType
from Helper import *


# Vibrant and natural-inspired colors
White = (255, 255, 255)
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
GoldenYellow = (255, 223, 0)
WarmCocoa = (139, 69, 19)
AzureBlue = (0, 127, 255)
EmeraldGreen = (0, 204, 102)
CrimsonRed = (220, 20, 60)
SandyBeige = (244, 164, 96)
AmethystPurple = (153, 102, 204)
DaisyYellow = (255, 204, 0)
MossyGreen = (0, 128, 0)
TangerineOrange = (255, 165, 0)
SkyGray = (135, 206, 235)
CharcoalGray = (54, 69, 79)
PlumPurple = (221, 160, 221)
ButtercreamYellow = (255, 253, 208)
ForestBrown = (139, 69, 19)
RoseGold = (183, 110, 121)
RoyalBlue = (65, 105, 225)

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
    WordType.Vocative: WarmCocoa,
    WordType.Particle: White,
    WordType.Specification: LeafGreen,
    WordType.Possession: GoldenYellow,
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

    def __str__(self) -> str:
        return self.japanese_punctuated, "→", self.english

    def __repr__(self) -> str:
        return str(self)