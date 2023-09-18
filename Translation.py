
from WordType import WordType


class Translation:
    def __init__(self, japanese: str, english: str, word_type: WordType):
        self.japanese = japanese
        self.english = english
        self.word_type = word_type
        self.japanese_words = self.japanese.split(' ')
        self.japanese_words_count = len(self.japanese_words)

    def find_term_in_verse(self, verse):
        """
        Because there can be multiple japanese words per translation, this is a bit more complex.
        Example:
        verse.japanese_words = ["zankoku" , "na", "tenshi", "no" , "you", "ni"] 
        self.japanese_words = ["you", "ni"]
        Then it should return the JapaneseTerm at index = 4 because there is "you ni".
        """

        for index in range(len(verse.japanese_words)):

            hit = True
            for added_index, word in enumerate(self.japanese_words):
                word_in_verse = verse.japanese_words[index + added_index]
                if word == word_in_verse:
                    hit = True
                else:
                    hit = False
                    break

            if hit == True:
                terms = verse.japanese_terms[index:index +
                                             self.japanese_words_count]
                print(self.english, "->",
                      ' '.join([term.romaji for term in terms]), terms[0].color)
                return terms[0]

        return None

    def __str__(self) -> str:
        return self.japanese, "→", self.english
