
from WordType import WordType
from Helper import *
import kysplitter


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

Consonants = ["b", "d", "f", "g", "h", "k", "m",
              "n", "p", "r", "sh", "s", "t", "w", "y", "z"]
Vowels = ["a", "e", "i", "o", "u"]

Chōonpu_By_Vowels = {
    ("a", "a"): "ā",
    ("e", "e"): "ē",
    ("i", "i"): "ī",
    ("o", "o"): "ō",
    ("u", "u"): "ū",
    ("e", "i"): "ē",
    ("o", "u"): "ō"
}


def get_chōonpu(syllable, next_syllable):
    if next_syllable not in Vowels:
        return None

    for consonant in Consonants:
        if syllable.startswith(consonant):
            vowel = syllable[len(consonant):]
            if vowel in Vowels:
                value = Chōonpu_By_Vowels.get((vowel, next_syllable), None)
                if value is not None:
                    return consonant + value
            break

    return None


def get_syllables(word):
    """ Splits the word into syllables. """

    syllables = kysplitter.k_array_syl(word)

    # Only use splits with alphabetic characters
    syllables = [split for split in syllables if any(
        char.isalpha() for char in split)]

    # Remove empty splits
    syllables = [split for split in syllables if split.strip()]

    if len(syllables) <= 1:
        return syllables

    # Convert 'so k ka' to 'so kka'
    merged_syllables = []
    index = 0
    while index < len(syllables):
        syllable = syllables[index]

        if index < len(syllables) - 1:
            next_syllables = syllables[index + 1]

            # Check if split is a single consonant and next split starts with it
            if (syllable in Consonants and next_syllables.startswith(syllable)) or next_syllables == "n":
                syllable += next_syllables
                index += 1
            else:
                # Merge chōonpus
                chōonpu = get_chōonpu(syllable, next_syllables)
                if chōonpu != None:
                    syllable = chōonpu
                    index += 1

        merged_syllables.append(syllable)
        index += 1

    return merged_syllables


class Translation:
    def __init__(self, japanese_punctuated: str, english_punctuated: str, color, word_type: WordType, indexes_in_english_sentence=None):
        """ Indexes can be given as int or list[int] in case automatic extraction can be ambigious or not lead to expected results. """
        self.japanese_punctuated = japanese_punctuated
        self.japanese = remove_nonletters(japanese_punctuated)
        self.japanese_words = self.japanese.split(' ')
        self.japanese_words_count = len(self.japanese_words)
        self.syllable_lists = [get_syllables(
            word) for word in self.japanese_words]
        self.syllables = []
        for syllable_list in self.syllable_lists:
            self.syllables.extend(syllable_list)
        self.syllable_count = len(self.syllables)

        self.english_punctuated = english_punctuated
        self.english = remove_nonletters(english_punctuated)
        self.english_words = self.english.split(' ')
        self.english_word_count = len(self.english_words)
        if isinstance(indexes_in_english_sentence, int):
            self.indexes_in_english_sentence = [indexes_in_english_sentence]
        else:
            self.indexes_in_english_sentence = indexes_in_english_sentence

        self.color = color
        self.word_type = word_type
        # self.color = ColorByWordType[word_type]

        self.term = None

    def __str__(self) -> str:
        return self.japanese_punctuated + " → " + self.english

    def __repr__(self) -> str:
        return str(self)
