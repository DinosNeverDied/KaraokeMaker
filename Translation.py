
from WordType import WordType
from Helper import *
import kysplitter
import math
from colorsys import rgb_to_hsv, hsv_to_rgb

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

Consonants = ["b", "d", "f", "g", "h", "k", "m",
              "n", "p", "r", "sh", "s", "t", "w", "y", "z"]
Vowels = ["a", "e", "i", "o", "u"]

Chōonpu_By_Vowels = {
    ("a", "a"): "ā",
    ("e", "e"): "ē",
    ("i", "i"): "ī",
    ("o", "o"): "ō",
    ("u", "u"): "ū",
    # ("e", "i"): "ē", # Does not work for unmei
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

ColorByWord = {
    "Zankoku": (192, 57, 43),  # Cruel
    "tenshi": (255, 235, 156),  # Angle
    "yō": (120, 170, 190),  # Like
    "Shonen": (128, 128, 255),  # Young Boy
    "yo,": (255, 204, 102),  # Oh
    "shinwa": (255, 165, 0),  # A Legend
    "nare": (0, 128, 0),  # Become
    "Aoi": (33, 33, 222),  # Blue
    "kaze": (135, 206, 235),  # Light Sky Blue
    "ima": (0, 128, 0),  # Now
    "mune": (173, 45, 45),  # The Heart
    "no": (128, 0, 128),  # Of The
    "doa": (139, 69, 19),  # The Door
    "tataitemo": (255, 99, 71),  # Knocking
    "Watashi": (173, 45, 45),  # Me
    "dake": (0, 128, 0),  # Only
    "tada": (0, 128, 0),  # Only
    "mitsumete": (0, 0, 128),  # Look At1
    "Hohoenderu": (255, 255, 204),  # Are Smiling
    "anata": (173, 45, 45),  # You
    "Sotto": (173, 216, 230),  # Gently
    "fureru": (255, 192, 203),  # Touching
    "mono": (111, 111, 111),  # Something
    "motomeru": (0, 255, 0),  # Seeking Out (Green)
    "koto": (255, 0, 0),  # It (Red)
    "muchuu": (255, 192, 203),  # Obsessed with (Pink)
    "Unmei": (255, 69, 0),  # Fate (Orange)
    "sae": (255, 255, 255),  # Even (White)
    "mada": (128, 128, 128),  # Yet (Gray)
    "shiranai": (0, 0, 0),  # Don't Know (Black)
    "itaikena": (255, 165, 0),  # Innocent Eyes (Orange)
    "hitomi": (0, 0, 255),  # Eyes (Blue)
    "Dakedo": (128, 0, 0),  # But (Maroon)
    "itsuka": (255, 165, 0),  # Someday (Orange)
    "kizuku": (255, 215, 0),  # Notice (Yellow)
    "deshou": (0, 255, 0),  # I Suppose (Green)
        "Sono": (255, 69, 0),  # That (Orange)
    "senaka": (128, 128, 128),  # Back (Gray)
    "ni": (255, 0, 0),  # To (Red)
    "wa": (0, 255, 0),
        "Hane": (255, 255, 0),  # Feathers/Wings (Yellow)
    "ga": (128, 128, 128),  # Subject Marker (Gray)
    "aru": (0, 255, 0),  # Exists (Green)
    "koto": (0, 0, 255),  # Thing (Blue)
    "Haruka": (0, 0, 128),  # Far (Navy Blue)
    "mirai": (0, 128, 255),  # Future (Light Blue)
    "mezasu": (0, 255, 0),  # Aim (Green)
    "tame": (255, 165, 0),  # For (Orange)
    "Hane": (255, 255, 0),  # Feathers/Wings (Yellow)
    "aru": (0, 128, 0),  # Has (Green)
    "Hotobashiru": (255, 0, 0),  # Surging (Red)
    "atsui": (255, 69, 0),  # Hot (Orange)
    "patosu": (255, 0, 255), # Pathos (Purple)
    "Omoide": (255, 165, 0),  # Memories (Orange)
    "wo": (128, 128, 128),  # Direct Object Marker (Gray)
    "uragiru": (255, 0, 0),  # Betraying (Red)
    "nara": (0, 255, 0),  # Conditional Particle (Green)
}

def get_distanced_color(word, color, color_to_dissociate, min_distance):
    """
    input_color = (255, 240, 240)
    color_to_distance_from = (255, 255, 255)
    desired_distance = 100
    """

    # (hue, sat, val) = rgb_to_hsv(color)

    # new_color = hsv_to_rgb(hue, sat, val)
    # return new_color

    if min_distance == 0:
        return color
    
    r1, g1, b1 = color
    r2, g2, b2 = color_to_dissociate

    color_distance = max(1, abs(r1 - r2) + abs(g1 - g2) + abs(b1 - b2) )

    if color_distance < min_distance:
        delta = min_distance - color_distance
        delta_third = delta / 3.0
        new_color = (int(r1 - delta_third),
                     int(g1 - delta_third),
                     int(b1 - delta_third))
        return new_color
    
    return color

class Translation:
    def __init__(self,
                 japanese_punctuated: str,
                 english_punctuated: str = "",
                 indexes_in_english_sentence=None):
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

        # Get color by word or use white
        color = ColorByWord.get(self.japanese, White)
        # self.color = get_distanced_color(self.japanese, color, White, 0)
        self.color = get_distanced_color(self.japanese, color, White, 200)
        if color != self.color:
            print(color,"=>",self.color)
        # self.word_type = word_type
        # self.color = ColorByWordType[word_type]

        self.term = None

    def __str__(self) -> str:
        return self.japanese_punctuated + " → " + self.english

    def __repr__(self) -> str:
        return str(self)
