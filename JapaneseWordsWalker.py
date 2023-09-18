from JapaneseWord import JapaneseWord
from JapaneseSong import JapaneseSong


class LyricsWalker:

    def __init__(self, song: JapaneseSong):
        self.song = song
        self.lines = song.japanese_verses
        # self.words = words
        # self.word_count = len(words)
        self.line_index = -1
        self.word_index = 0
        self.syllable_index = -1  # Syllable index inside the current word

        self.advance_line()

    @property
    def current_word(self):
        if 0 <= self.word_index < self.current_line.word_count:
            return self.current_line.words[self.word_index]
        else:
            return None

    @property
    def current_syllable(self):
        return self.current_word.syllables[self.syllable_index]

    def reset(self):
        self.word_index = 0
        self.syllable_index = 0

    def advance_line(self):
        """ When certain key is press, advanced to the next line in lyrics.
        Returns false when song is complete. """
        self.line_index += 1
        self.word_index = 0

        if self.line_index >= len(self.lines):
            return False

        self.current_line = self.song.japanese_verses[self.line_index]

        return True

    def advance_word(self):
        """ Returns false when song is complete. """
        self.word_index += 1
        self.syllable_index = 0

        if self.word_index >= self.current_line.word_count:
            return self.advance_line()

        return True

    def advance_syllable(self):
        """ Goes to the next syllable or word. Returns false when song is complete. """
        self.syllable_index += 1

        if self.syllable_index >= self.current_word.syllable_count:
            return self.advance_word()

        return True

    def get_all_syllables(self):
        syllables = []
        for word in self.current_line.words:
            syllables.extend(word.syllables)
        return syllables
