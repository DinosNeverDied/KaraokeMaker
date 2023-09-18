from JapaneseTerm import JapaneseTerm
from JapaneseSong import JapaneseSong
from Verse import Verse


class LyricsWalker:

    def __init__(self, verses: list[Verse]):
        self.verses = verses
        self.verse_index = -1
        self.word_index = 0
        self.syllable_index = -1  # Syllable index inside the current word

        self.advance_verse()

    @property
    def current_word(self):
        if 0 <= self.word_index < self.current_verse.word_count:
            return self.current_verse.japanese_terms[self.word_index]
        else:
            return None

    @property
    def current_syllable(self):
        return self.current_word.syllables[self.syllable_index]

    def reset(self):
        self.word_index = 0
        self.syllable_index = 0

    def advance_verse(self):
        """ When certain key is press, advanced to the next line in lyrics.
        Returns false when song is complete. """
        self.verse_index += 1
        self.word_index = 0

        if self.verse_index >= len(self.verses):
            return False

        self.current_verse = self.verses[self.verse_index]

        return True

    def advance_word(self):
        """ Returns false when song is complete. """
        self.word_index += 1
        self.syllable_index = 0

        if self.word_index >= self.current_verse.word_count:
            return self.advance_verse()

        return True

    def advance_syllable(self):
        """ Goes to the next syllable or word. Returns false when song is complete. """
        self.syllable_index += 1

        if self.syllable_index >= self.current_word.syllable_count:
            return self.advance_word()

        return True

    def get_all_syllables(self):
        syllables = []
        for word in self.current_verse.japanese_terms:
            syllables.extend(word.syllables)
        return syllables
