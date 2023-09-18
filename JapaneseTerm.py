from cihai.core import Cihai
from WordType import WordType
import kysplitter
from random import randint
from romajiToHiragana import romajiToHiragana, romajiToKatakana

from jamdict import Jamdict
jam = Jamdict(r"E:\Coding\KaraokeMaker\jamdict.db")
result = jam.lookup('食べ%る')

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


def get_random_color():
    return (randint(0, 255), randint(0, 255), randint(0, 255))


class JapaneseTerm:
    """ This is a single Japanese word with extra information like color. """

    def __init__(self, romaji):
        self.romaji = romaji
        self.syllables = self.get_syllables(romaji)
        self.syllable_count = len(self.syllables)
        self.color = get_random_color()

        # self.translations = self.get_translations(romaji)

    def get_translations(self, romaji):
        """ Get all possible translations for the given romaji. """
        entries = []

        # Hiragana
        result = jam.lookup(romajiToHiragana(romaji))
        entries.extend(result.entries)

        if len(entries) == 0:
            # Katakana
            result = jam.lookup(romajiToKatakana(romaji))
            entries.extend(result.entries)

        translations = []
        for entry in entries:
            for sense in entry.senses:
                translations.extend([gloss.text for gloss in sense.gloss])

        return translations

    def has_meanining(self, english_word):
        return english_word in self.translations

    def get_syllables(self, word):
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

    def __str__(self) -> str:
        return self.romaji
