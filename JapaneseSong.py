from JapaneseWord import JapaneseWord

""" This file handles automatical mapping of japanese lyrics to english translation (both must be given). 
This may be currently too complex and I don't learn Japanese in the process, so let's postpone it for later. """


class JapaneseSong:
    def __init__(self, lyrics, translation):
        self.lyrics = lyrics
        self.translation = translation
        self.lyrics_lines = [
            line for line in lyrics.splitlines() if line != ""]
        self.translation_lines = [
            line for line in translation.splitlines() if line != ""]
        self.english_verses = [EnglishVerse(line)
                               for line in self.translation_lines]
        self.japanese_verses = [JapaneseVerse(line, self.english_verses)
                                for line in self.lyrics_lines]


class JapaneseVerse:
    def __init__(self, text, english_verses):
        self.text = text
        splits = text.split(' ')
        self.words = [JapaneseWord(split) for split in splits]
        self.word_count = len(self.words)

        similarity_by_english_verse = {}
        for english_verse in english_verses:
            similarity = 0
            for word in self.words:
                for english_word in english_verse.words:
                    if word.has_meanining(english_word):
                        similarity += 1
            similarity_by_english_verse[english_verse] = similarity
            verse_with_highest_similarity = max(
                similarity_by_english_verse, key=lambda verse: similarity_by_english_verse[verse])
        xx = 0


class EnglishVerse:
    def __init__(self, text):
        self.text = text
        self.words = text.split(' ')
        self.word_count = len(self.words)
