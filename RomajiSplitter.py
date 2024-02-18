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


class Hit:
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
    def find_hits(text, start_delimiter = '[', end_delimiter = ']'):
        """ Goes through the text and finds hits defined by start and end delimiter."""
        hit = None
        hits: list[Hit] = []
        for index, char in enumerate(text):
            if char == start_delimiter:
                hit = Hit(index)
                hits.append(hit)
            elif char == end_delimiter:
                hit.end_index = index
                hit = None
            elif hit != None:
                hit.text += char
                
        return hits


def truncate_inbetween(text, start_index, end_index):
    """ Truncates the string by removing the inner text using start and end index. """
    return text[:start_index] + text[end_index + 1:]


def split_romaji_into_syllables(word) -> list[str]:
    """ Splits the japanese romaji word into it syllables. Applied choonpu. """

    # Find hits of [bla] because [] marks syllables that are not splitted
    hits = Hit.find_hits(word)
    hits_reverse = get_reversed_list(hits)
    
    # Delete hits to prevent splitting (in reverse order so index is correct)
    for hit in hits_reverse:
        word = truncate_inbetween(word, hit.start_index, hit.end_index)
        
    # Split word using kysplitter
    syllables = kysplitter.k_array_syl(word)

    # Readd hits after splitting was applied
    for hit in hits:
        index = 0
        for syllable_index, syllable in enumerate(syllables):
            if index == hit.start_index:
                syllables.insert(syllable_index, hit.text)
                index += len(hit.text)
            index += len(syllable)
    
    # Remove syllables without letters
    syllables = [syllable for syllable in syllables if any(
        char.isalpha() for char in syllable)]

    # Remove empty syllables
    syllables = [syllable for syllable in syllables if syllable.strip()]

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
