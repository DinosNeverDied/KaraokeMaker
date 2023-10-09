
import kysplitter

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


def split_romaji_into_syllables(word) -> list[str]:
    """ Splits the japanese romaji word into it syllables.  Applied choonpu. """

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
