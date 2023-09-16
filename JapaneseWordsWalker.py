from JapaneseWord import JapaneseWord


class JapaneseWordsWalker:

    def __init__(self, words: list[JapaneseWord]):
        assert(len(words) > 0)
        self.words = words
        self.word_count = len(words)
        self.word_index = 0
        self.syllable_index = -1 # Syllable index inside the current word

    @property
    def current_word(self):
        if 0 <= self.word_index < len(self.words):
            return self.words[self.word_index]
        else:
            return None

    @property
    def current_syllable(self):
        return self.current_word.syllables[self.syllable_index]
    
    def reset(self):
        self.word_index = 0
        self.syllable_index = 0

    def increment(self):
        """ Goes to the next syllable or word. Returns false when no words/syllables available anymore. """
        self.syllable_index += 1

        if self.syllable_index >= self.current_word.syllable_count:
            self.word_index += 1
            self.syllable_index = 0

        return self.current_word != None
    
    def get_all_syllables(self):
        syllables = []
        for word in self.words:
            syllables.extend(word.syllables)
        return syllables