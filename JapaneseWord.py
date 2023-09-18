from cihai.core import Cihai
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


cihai = Cihai()
if not cihai.unihan.is_bootstrapped:  # download and install Unihan to db
    cihai.unihan.bootstrap()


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


class JapaneseWord:
    def __init__(self, romaji):
        self.romaji = romaji
        self.syllables = self.get_syllables(romaji)
        self.syllable_count = len(self.syllables)
        self.color = get_random_color()

        # self.translations = self.get_translations(romaji)

    def get_translations(self, romaji):
        entries = []

        # Hiragana
        result = jam.lookup(romajiToHiragana(romaji))
        entries.extend(result.entries)

        if len(entries) == 0:
            # Katakana
            result = jam.lookup(romajiToKatakana(romaji))
            entries.extend(result.entries)

        # for line in English_Lines:
        #     for word in line.split(' '):
        translations = []
        for entry in entries:
            for sense in entry.senses:
                # for form in sense.gloss:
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
