import kysplitter
from Helper import *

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
    """ Merges two syllables into a single chōonpu if possible. """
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


class StringMatch:
    """ A match inside a string defined by start and end index. """
    
    def __init__(self, start_index: int):
        self.text: str = ""
        self.start_index: int = start_index
        self.end_index: int = -1


    def __str__(self) -> str:
        return f"{self.text}: {self.start_index} to {self.end_index}"
    
    
    def __repr__(self) -> str:
        return self.__str__()
    
    
    @staticmethod
    def find_matches(text, start_delimiter, end_delimiter):
        """ Goes through the text and finds matches defined by start and end delimiter."""
        match = None
        matches: list[StringMatch] = []
        for index, char in enumerate(text):
            if char == start_delimiter:
                match = StringMatch(index)
                matches.append(match)
            elif char == end_delimiter:
                match.end_index = index
                match = None
            elif match != None:
                match.text += char
                
        return matches


def truncate_inbetween(text, start_index, end_index):
    """ Truncates the string by removing the inner text using start and end index. """
    return text[:start_index] + text[end_index + 1:]


def split_romaji_into_syllables_with_chōonpu(word) -> list[str]:
    """ Splits the japanese romaji word into its syllables and applies chōonpu. """
    syllables = split_romaji_into_syllables(word)
    if syllables:
        syllables = merge_syllables(syllables)
    return syllables
    
    
def split_romaji_into_syllables(word) -> list[str]:
    """ Splits the japanese romaji word into its syllables. """

    # [foo] marks syllables that are not splitted
    # Find matches of text inside braces braces
    matches = StringMatch.find_matches(word, '[', ']')
    
    if matches:
        # Remove text inside matches as this text must not be not split.
        # Do this in reverse order so index is correct.
        truncated_word = word
        matches_reverse = get_reversed_list(matches)
        for match in matches_reverse:
            truncated_word = truncate_inbetween(truncated_word, match.start_index, match.end_index)
            
        # Split word using kysplitter
        syllables = kysplitter.k_array_syl(truncated_word)

        # Readd matches after splitting
        for match in matches:
            index = 0
            for syllable_index, syllable in enumerate(syllables):
                if index == match.start_index:
                    syllables.insert(syllable_index, match.text)
                    index += len(match.text)
                index += len(syllable)
                
        syllablesNormal = kysplitter.k_array_syl(word)
        print("Splitted word with matches: ", word, " => ", syllables)
    else:
        syllables = kysplitter.k_array_syl(word)
          
    # Remove syllables without letters
    syllables = [syllable for syllable in syllables if any(
        char.isalpha() for char in syllable)]

    # Remove empty syllables
    syllables = [syllable for syllable in syllables if syllable.strip()]

    return syllables


def merge_syllables(syllables) -> list[str]:
    """ For instance, converts "so k ka" to "so kka" """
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
