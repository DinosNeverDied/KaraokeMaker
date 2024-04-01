from ColorType import ColorType
from Japanese.WordType import WordType
from Helper import *
from Helper import *
from ColorHelper import *
from Japanese.RomajiSplitter import *
from Gui.color_by_word import color_by_word
from Helper import *
from logging import *

# For context-related coloring
previous_translation = None

particles_connected_to_previous_term = [
    "na",
    "ni",
    "wa",
    "ga",
    "wo",
    "no",
]  # "wa", "ni", "ga", "no", "e", "de", "to", "kara", "made", "yori", "toshite", "nara", "ni taishite", "ni kanshite", "ni tsuite", "ni yotte", "ni shitagatte", "ni hanshite", "ni kurabete", "ni oujite", "ni oujite"]


class EnglishJapaneseTranslation:
    """A translation of a word or term from Japanese to English."""

    def __init__(
        self,
        japanese_punctuated: str,
        english_punctuated: str = "",
        english_word_indices: list = [],
        japanese_word_indices: list = [],
        japanese_syllable_indices: list = [],
        color=None,
    ):
        """Indexes can be given as int or list[int] in case automatic extraction can be ambigious or not lead to expected results."""

        self.color_type: ColorType = ColorType.Undefined
        """ Based on what is this world colorized? """

        self.japanese_punctuated = japanese_punctuated
        """ Given in romaji without choonpu. """

        self.english_punctuated = english_punctuated

        self.japanese_plain = remove_nonletters(japanese_punctuated, True, ["[", "]"])
        """ Japanese translation without symbols, without choonpu. """

        self.japanese_words_plain = self.japanese_plain.split(" ")
        """ Without symbols and choonpu. """

        self.syllable_lists = [
            split_romaji_into_syllables_with_chōonpu(word)
            for word in self.japanese_words_plain
        ]
        """ Given in choonpu. """

        self.japanese_words = ["".join(it) for it in self.syllable_lists if it]
        """ Given in choonpu. """

        self.japanese_words_count: int = len(self.japanese_words)

        self.japanese = " ".join(self.japanese_words)
        """ Given in choonpu. """

        self.japanese_syllables: list[str] = []
        """ Given in choonpu. """

        # For manually assigning multiple english words to the japanese term. This will be assigned
        self.english_word_indices: list[int] = english_word_indices
        # TESTE ES IN JAPANISCH (weiß nicht obs funzt)
        self.japanese_word_indices: list[int] = japanese_word_indices
        self.japanese_syllable_indices: list[int] = japanese_syllable_indices

        for syllable_list in self.syllable_lists:
            self.japanese_syllables.extend(syllable_list)
        self.japanese_syllable_count: int = len(self.japanese_syllables)

        self.english = remove_nonletters(english_punctuated)
        self.english_words = self.english.split(" ")
        self.english_words_count = len(self.english_words)

        # Get color by word or use gray
        global previous_translation
        if (
            self.japanese in particles_connected_to_previous_term
            and previous_translation
        ):
            self.color = average_color(previous_translation.color, White)
            # self.color = change_saturation(change_brightness(previous_translation.color, 0.25), -0.25)
            self.color_type = ColorType.Particle
        elif self.english == "":
            self.color = Gray
            self.color_type = ColorType.EmptyTranslation
        elif color != None:
            self.color = color
            self.color_type = ColorType.OverrideColor
        elif color := color_by_word.get(self.japanese.lower()):
            if isinstance(color, list):
                color = color[0]
            # self.color = normalize_color(color)
            self.color = color
            self.color_type = ColorType.ColorByWord
        else:
            # warn(
            #     f"No color found for: {self.japanese.lower()} - Check color_by_word.by"
            # )
            # self.color = self.config.default_color # No config available here!
            self.color = Gray
            self.color_type = ColorType.Undefined

        # if self.color == (152, 237, 152):
        #     info("JO")

        self.term = None

        previous_translation = self

    def set_indices(
        self,
        english_words: list[str],
        japanese_words: list[str],
        japanese_syllables: list[str],
    ) -> None:
        """Determines the indices at which position the given english/japanese words and japanese syllables occure in the sentence."""
        # Set english_word_indices
        if self.english != "" and self.english_word_indices == []:
            if self.english_words_count >= 1:
                self.english_word_indices = find_substring_indices(
                    [it.lower() for it in english_words],
                    [it.lower() for it in self.english_words],
                )
                # info(
                #     f"{self}: {' '.join(str(index) for index in self.english_word_indices)}"
                # )

        # Set japanese_word_indices
        if self.japanese != "" and self.japanese_word_indices == []:
            if self.japanese_words_count >= 1:
                self.japanese_word_indices = find_substring_indices(
                    [it.lower() for it in japanese_words],
                    [it.lower() for it in self.japanese_words],
                )
                # info(
                #     f"{self}: {' '.join(str(index) for index in self.japanese_word_indices)}"
                # )

        # Set japanese_syllable_indices
        if self.japanese != "" and self.japanese_syllable_indices == []:
            if self.japanese_syllable_count >= 1:
                self.japanese_syllable_indices = find_substring_indices(
                    [it.lower() for it in japanese_syllables],
                    [it.lower() for it in self.japanese_syllables],
                )
                # info(
                #     f"{self}: {' '.join(str(index) for index in self.japanese_syllable_indices)}"
                # )

    def __str__(self) -> str:
        return self.japanese_punctuated + " → " + self.english

    def __repr__(self) -> str:
        return str(self)

    def copy(self):
        return EnglishJapaneseTranslation(
            self.japanese_punctuated,
            self.english_punctuated,
            self.english_word_indices,
            self.japanese_word_indices,
            self.japanese_syllable_indices,
        )


def find_substring_indices(items, sub_items):
    """Returns all indices of the sub items in the list of items."""
    indices = []
    index = 0

    while True:
        try:
            index = items.index(sub_items[0], index)
        except ValueError:
            break

        if items[index : index + len(sub_items)] == sub_items:
            end = index + len(sub_items) - 1
            indices.extend(range(index, end + 1))

        index += 1

    return indices


def str2(float_value):
    # return str(round(float, 2))
    return "{:.2f}".format(float_value)
