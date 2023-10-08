from WordType import WordType
from Helper import *
import math
from ColorHelper import *
from RomajiSplitter import *

# For context-related coloring
previous_translation = None

particles_connected_to_previous_term = ["na", "ni", "wa", "ga", "wo", "no"] # "wa", "ni", "ga", "no", "e", "de", "to", "kara", "made", "yori", "toshite", "nara", "ni taishite", "ni kanshite", "ni tsuite", "ni yotte", "ni shitagatte", "ni hanshite", "ni kurabete", "ni oujite", "ni oujite"]

class Translation:
    def __init__(self,
                 japanese_punctuated: str,
                 english_punctuated: str = "",
                 english_term_indices=None,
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

        # For manually assigning multiple english words to the japanese term. This will be assigned
        if isinstance(english_term_indices, int):
            self.english_term_indices = [english_term_indices]
        else:
            self.english_term_indices = english_term_indices
                   
        # Get color by word or use white
        global previous_translation
        if self.japanese in particles_connected_to_previous_term and previous_translation:
            self.color = average_color(previous_translation.color, White)
            # self.color = change_saturation(change_brightness(previous_translation.color, 0.25), -0.25)
            self.color_type = "particle"
        elif self.english == "":
            self.color = White
            self.color_type = "no translation"
        elif color != None:
            self.color = color
            self.color_type = "override color"
        elif self.japanese.lower() in ColorByWord:
            color = ColorByWord[self.japanese.lower()]
            if isinstance(color, list):
                color = color[0]
            # self.color = normalize_color(color)
            self.color = color
            self.color_type = "dictionary"
        else:
            self.color = White
            self.color_type = "default"

        self.term = None

        previous_translation = self

    def set_english_term_indices(self, english_words) -> None:
        if self.english != "" and self.english_term_indices == None:
            if self.english_word_count >= 1:
                self.english_term_indices = find_substring_indices(
                    [word.lower() for word in english_words],
                    [word.lower() for word in self.english_words])
                print(str(self) + ": " +
                        ' '.join(str(index) for index in [self.english_term_indices]))
                
    def __str__(self) -> str:
        return self.japanese_punctuated + " → " + self.english

    def __repr__(self) -> str:
        return str(self)
    
def find_substring_indices(items, sub_items):
    """ Returns all indices of the sub items in the list of items. """
    indices = []
    index = 0

    while True:
        try:
            index = items.index(sub_items[0], index)
        except ValueError:
            break

        if items[index:index+len(sub_items)] == sub_items:
            end = index + len(sub_items) - 1
            indices.extend(range(index, end + 1))

        index += 1

    return indices

def str2(float):
    return str(round(float, 2))
 
# Colors
Green = (50, 220, 50)
Orange = (220, 140, 20)
Red = (240, 40, 40)
Pink = (240, 170, 170)
Blue = (40, 160, 240)
Yellow = (220, 220, 30)
Purple = (230, 30, 230)
Cyan = (30, 220, 220)
# Dark colors
DarkPurple = (150, 30, 150)
DarkBlue = (60, 70, 210)
DarkRed = (190, 60, 60)
DarkOrange = (180, 30, 10)
DarkGreen = (20, 160, 120)
# Other colors
LightBlue = (110, 180, 240)
Brown = (150, 110, 70)
Gray = (150, 150, 150)

TranslationColors = [Green, Orange, Red, Pink, Blue, Yellow, Purple, Cyan, DarkPurple, DarkBlue, DarkRed, DarkOrange, DarkGreen, LightBlue, Brown, Gray]

ColorByWord = {
    "no": Gray,
    "ni": Orange,  # To, with
    # "de": (255, 165, 0),  # Means, method
    # "wa": (0, 255, 0),
    # "ga": (128, 128, 128),  # Subject Marker (Gray)
    # "wo": (128, 128, 128),  # Direct Object Marker (Gray)
    "zankoku": DarkRed,  # Cruel
    "tenshi": Yellow,  # Angle
    "yō ni": LightBlue,  # Like
    "shonen": Purple,  # Young Boy
    "yo": Red,  # Oh
    "shinwa": Orange,  # A Legend
    "nare": Green,  # Become
    "aoi": DarkBlue,  # Blue
    "kaze": LightBlue,  # Light Sky Blue
    "ima": Green,  # Now
    "mune": Red,  # The Heart
    "doa": Brown,  # The Door
    "tataitemo": Orange,  # Knocking
    "watashi": DarkRed,  # Me
    "dake": Green,  # Only
    "tada": Yellow,  # Nothing special / nothing but
    "mitsumete": DarkBlue,  # Look At1
    "hohoenderu": Yellow,  # Are Smiling
    "anata": DarkRed,  # You
    "sotto": LightBlue,  # Gently
    "fureru": Pink,  # Touching
    "mono": Gray,  # Something
    "motomeru": Green,  # Seeking Out (Green)
    "koto": Gray,  # It (Red)
    "muchuu": Pink,  # Obsessed with (Pink)
    "unmei": DarkOrange,  # Fate (Orange)
    "sae": Gray,  # Even (White)
    "mada": Gray,  # Yet (Gray)
    "shiranai": DarkPurple,  # Don't Know (Black)
    "itaikena": Orange,  # Innocent Eyes (Orange)
    "hitomi": Blue,  # Eyes (Blue)
    "dakedo": DarkRed,  # But (Maroon)
    "itsuka": Orange,  # Someday (Orange)
    "kizuku": Yellow,  # Notice (Yellow)
    "deshou": Green,  # I Suppose (Green)
    "sono": Gray,  # That (Orange)
    "senaka": DarkOrange,  # Back (Gray)
    "hane": Yellow,  # Feathers/Wings (Yellow)
    "aru": Green,  # Exists (Green)
    "aru koto": Green,  # Exists (Green)
    "koto": Blue,  # Thing (Blue)
    "haruka": DarkBlue,  # Far (Navy Blue)
    "mirai": LightBlue,  # Future (Light Blue)
    "mezasu": Green,  # Aim (Green)
    "tame": Orange,  # For (Orange)
    "hane": Yellow,  # Feathers/Wings (Yellow)
    "hotobashiru": Blue,  # Surging (Red)
    "atsui": Red,  # Hot (Orange)
    "patosu": Purple, # Pathos (Purple)
    "omoide": Orange,  # Memories (Orange)
    "uragiru": Red,  # Betraying (Red)
    "nara": Green,  # if
    "teze": DarkPurple,  
    "madobe": LightBlue,  
    "kara": Gray,  
    "yagate": Yellow,  
    "tobitatsu": DarkGreen,  
    "kono": Gray,
    "sora": LightBlue,
    "daite": Orange,
    "kagayaku": Yellow,
}

# Partikel-Bedeutungen:
# no = Besitz / Zusammenhang
# ni = Ziel / Bestimmung
# de = Methode / Mittel
# ga = previous word was the subject
# wo = previous word was the object
# made = ... und Basta.
# na = Verbindet: <Adjektiv> na <Nomen>