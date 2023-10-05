from WordType import WordType
from Helper import *
import math
from ColorHelper import *
from RomajiSplitter import *

# For context-related coloring
previous_translation = None

class Translation:
    def __init__(self,
                 japanese_punctuated: str,
                 english_punctuated: str = "",
                 indexes_in_english_sentence=None,
                 color=None):
        """ Indexes can be given as int or list[int] in case automatic extraction can be ambigious or not lead to expected results. """
        self.japanese_punctuated = japanese_punctuated
        self.japanese = remove_nonletters(japanese_punctuated)
        self.japanese_words = self.japanese.split(' ')
        self.japanese_words_count = len(self.japanese_words)
        self.syllable_lists = [split_romaji_into_syllables(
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
        global previous_translation
        if self.japanese == "na" and previous_translation:
            self.color = change_saturation(change_brightness(previous_translation.color, 0.25), -0.25)
            self.color_type = "particle"
        elif self.english == "":
            self.color = White
            self.color_type = "no translation"
        elif color != None:
            self.color = color
            self.color_type = "override color"
        elif self.japanese.lower() in ColorByWord:
            color = ColorByWord[self.japanese.lower()]
            self.color = normalize_color(color)
            self.color_type = "dictionary"
        else:
            self.color = White
            self.color_type = "default"

        self.term = None

        previous_translation = self

    def __str__(self) -> str:
        return self.japanese_punctuated + " → " + self.english

    def __repr__(self) -> str:
        return str(self)

ColorByWord = {
    "no": (128, 128, 128),
    "ni": (255, 165, 0),  # To, with
    # "de": (255, 165, 0),  # Means, method
    # "wa": (0, 255, 0),
    # "ga": (128, 128, 128),  # Subject Marker (Gray)
    # "wo": (128, 128, 128),  # Direct Object Marker (Gray)
    "zankoku": (192, 57, 43),  # Cruel
    "tenshi": (255, 235, 156),  # Angle
    "yō ni": (120, 170, 190),  # Like
    "shonen": (128, 128, 255),  # Young Boy
    "yo": (255, 204, 102),  # Oh
    "shinwa": (255, 165, 0),  # A Legend
    "nare": (0, 128, 0),  # Become
    "aoi": (33, 33, 222),  # Blue
    "kaze": (135, 206, 235),  # Light Sky Blue
    "ima": (0, 128, 0),  # Now
    "mune": (173, 45, 45),  # The Heart
    "doa": (110, 55, 15),  # The Door
    "tataitemo": (255, 99, 71),  # Knocking
    "watashi": (173, 45, 45),  # Me
    "dake": (0, 128, 0),  # Only
    "tada": (0, 128, 0),  # Only
    "mitsumete": (0, 0, 128),  # Look At1
    "hohoenderu": (255, 255, 204),  # Are Smiling
    "anata": (173, 45, 45),  # You
    "sotto": (173, 216, 230),  # Gently
    "fureru": (255, 192, 203),  # Touching
    "mono": (111, 111, 111),  # Something
    "motomeru": (0, 255, 0),  # Seeking Out (Green)
    "koto": (255, 0, 0),  # It (Red)
    "muchuu": (255, 192, 203),  # Obsessed with (Pink)
    "unmei": (255, 69, 0),  # Fate (Orange)
    "sae": (255, 255, 255),  # Even (White)
    "mada": (218, 165, 32),  # Yet (Gray)
    "shiranai": (100, 120, 130),  # Don't Know (Black)
    "itaikena": (255, 165, 0),  # Innocent Eyes (Orange)
    "hitomi": (0, 0, 255),  # Eyes (Blue)
    "dakedo": (128, 0, 0),  # But (Maroon)
    "itsuka": (255, 165, 0),  # Someday (Orange)
    "kizuku": (255, 215, 0),  # Notice (Yellow)
    "deshou": (0, 255, 0),  # I Suppose (Green)
    "sono": (255, 69, 0),  # That (Orange)
    "senaka": (128, 128, 128),  # Back (Gray)
    "hane": (255, 255, 0),  # Feathers/Wings (Yellow)
    "aru": (0, 255, 0),  # Exists (Green)
    "aru koto": (0, 255, 0),  # Exists (Green)
    "koto": (0, 0, 255),  # Thing (Blue)
    "haruka": (0, 0, 128),  # Far (Navy Blue)
    "mirai": (0, 128, 255),  # Future (Light Blue)
    "mezasu": (0, 255, 0),  # Aim (Green)
    "tame": (255, 165, 0),  # For (Orange)
    "hane": (255, 255, 0),  # Feathers/Wings (Yellow)
    "aru": (0, 128, 0),  # Has (Green)
    "hotobashiru": (255, 0, 0),  # Surging (Red)
    "atsui": (255, 69, 0),  # Hot (Orange)
    "patosu": (255, 0, 255), # Pathos (Purple)
    "omoide": (255, 165, 0),  # Memories (Orange)
    "uragiru": (255, 0, 0),  # Betraying (Red)
    "nara": (0, 255, 0),  # if
    "teze": (128, 0, 128),  
    "madobe": (173, 216, 230),  
    "kara": (192, 192, 192),  
    "yagate": (1255, 255, 153),  
    "tobitatsu": (0, 153, 111),  
}
