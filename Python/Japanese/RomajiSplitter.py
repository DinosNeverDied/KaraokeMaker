import Japanese.kysplitter as kysplitter
from Helper import *
from logging import *

Consonants = [
    "b",
    "d",
    "f",
    "g",
    "h",
    "k",
    "m",
    "n",
    "p",
    "r",
    "sh",
    "s",
    "t",
    "w",
    "y",
    "z",
]

Vowels = ["a", "e", "i", "o", "u"]

Chōonpu_By_Vowels = {
    ("a", "a"): "ā",
    ("e", "e"): "ē",
    ("i", "i"): "ī",
    ("o", "o"): "ō",
    ("u", "u"): "ū",
    # ("e", "i"): "ē", # Does not work for unmei
    ("o", "u"): "ō",
}


def get_chōonpu(syllable, next_syllable):
    """Merges two syllables into a single chōonpu if possible."""
    if next_syllable not in Vowels:
        return None

    for consonant in Consonants:
        if syllable.startswith(consonant):
            vowel = syllable[len(consonant) :]
            if vowel in Vowels:
                value = Chōonpu_By_Vowels.get((vowel, next_syllable), None)
                if value is not None:
                    return consonant + value
            break

    return None


class StringMatch:
    """A match inside a string defined by start and end index."""

    def __init__(self, start_index: int):
        self.text: str = ""
        """ The text inside the delimiters. """

        self.start_index: int = start_index
        """ The index of the start delimiter."""

        self.end_index: int = -1
        """ The index of the end delimiter."""

        self.text_length: int = 0
        """ The total length of start to end index."""

    def set_end_index(self, end_index):
        self.end_index = end_index
        self.text_length = len(self.text)

    def __str__(self) -> str:
        return f"{self.text}: {self.start_index} to {self.end_index}"

    def __repr__(self) -> str:
        return self.__str__()

    @staticmethod
    def find_matches(text, start_delimiter, end_delimiter):
        """Goes through the text and finds matches defined by start and end delimiter. Returns the text without delimiters and the matches."""
        text_without_delimiters = ""
        match = None
        offset = 0
        matches: list[StringMatch] = []
        for index, char in enumerate(text):
            if char == start_delimiter:
                match = StringMatch(index + offset)
                offset -= 1
                matches.append(match)
            elif char == end_delimiter:
                offset -= 1
                match.set_end_index(index + offset)
                match = None
            else:
                text_without_delimiters += char
                if match != None:
                    match.text += char

        return (text_without_delimiters, matches)


def truncate_inbetween(text, start_index, end_index):
    """Truncates the string by removing the inner text using start and end index."""
    return text[:start_index] + text[end_index + 1 :]


def split_romaji_into_syllables_with_chōonpu(word) -> list[str]:
    """Splits the japanese romaji word into its syllables and applies chōonpu."""
    syllables = split_romaji_into_syllables(word)
    if syllables:
        syllables = merge_syllables(syllables)
    return syllables


def split_romaji_into_syllables(word) -> list[str]:
    """Splits the japanese romaji word into its syllables."""

    if word == "fumitodo[maru]":
        pass

    # The braces in [foobar] marks syllables that are not splitted, so foobar would stay ONE syllable
    if "[" in word:
        # Get the word without [ and ] abd get matches inside the braces
        (word_without_delimiters, matches) = StringMatch.find_matches(word, "[", "]")

        # Remove text inside matches as this text must not be not split.
        # Do this in reverse order so index is correct.
        word_with_matches_removed = word_without_delimiters
        matches_reverse = get_reversed_list(matches)
        for match in matches_reverse:
            word_with_matches_removed = truncate_inbetween(
                word_with_matches_removed, match.start_index, match.end_index
            )

        # Split word using kysplitter
        syllables = kysplitter.k_array_syl(
            word_with_matches_removed
        )  # Maches will be added later (why??)

        # Reinsert the text from the matches
        current_length = 0
        index_offset = 0
        if len(syllables) == 0 and len(matches) == 1:
            syllables.append(matches[0].text)
        else:
            for syllable_index, syllable in enumerate(syllables):
                # Check if there are matches and if the current syllable matches the start index
                while matches and (match := matches[0]).start_index == current_length:
                    # Insert match text into syllables
                    syllables.insert(syllable_index + index_offset, match.text)
                    current_length += match.text_length
                    index_offset += 1

                    # Remove the processed match
                    matches.pop(0)

                # Update current length
                current_length += len(syllable)

            # Add matches at the end
            for match in matches:
                syllables.append(match.text)

        # Syllables joined must make the whole word
        assert "".join(syllables) == word_without_delimiters

        syllablesNormal = kysplitter.k_array_syl(word)
        info("Splitted word with matches: ", word, " => ", syllables)
    else:
        syllables = kysplitter.k_array_syl(word)

    # Remove syllables without letters
    syllables = [
        syllable for syllable in syllables if any(char.isalpha() for char in syllable)
    ]

    # Remove empty syllables
    syllables = [syllable for syllable in syllables if syllable.strip()]

    return syllables


def merge_syllables(syllables) -> list[str]:
    """For instance, converts "so k ka" to "so kka" """
    merged_syllables = []
    index = 0
    while index < len(syllables):
        syllable = syllables[index]

        if index < len(syllables) - 1:
            next_syllables = syllables[index + 1]

            # Check if split is a single consonant and next split starts with it
            if (
                syllable in Consonants and next_syllables.startswith(syllable)
            ) or next_syllables == "n":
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
