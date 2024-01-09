from JapaneseTerm import JapaneseTerm
from Translation import *
from Helper import *
from ColorHelper import *
import json

translations_without_color: list[Translation] = []

def print_japanese_words_without_color():
    if len(translations_without_color) > 0:
        print("PLEASE EXTEND THE ColorByWord DICTIONARY")
        for translation in translations_without_color:
            print("    \"" + translation.japanese + "\": Gray, # " + translation.english)
    
class Verse:
    
    def __init__(self, romaji: str, english: str, translations: list[Translation], longer_fade_out_seconds = 0):
        self.romaji = romaji
        self.english = english
        self.translations = translations
        self.longer_fade_out_seconds = longer_fade_out_seconds
        
        self.syllables: list[str] = sum(
            (translation.japanese_syllables for translation in translations), [])
        self.syllable_count = len(self.syllables)

        # self.remove_nonletters(word) for word in romaji.split(' ')]
        self.terms: list[JapaneseTerm] = [
            JapaneseTerm(translation) for translation in translations]
        self.word_count = len(self.terms)
        self.japanese_words: list[str] = sum(
            (term.words for term in self.terms), [])

        splits = english.split(' ')
        self.english_words: list[str] = [
            remove_nonletters(split) for split in splits]
        self.english_word_count = len(self.english_words)
        self.japanese_word_count = len(self.japanese_words)

        self.japanese_syllables: list[str] = []
        for translation in translations:
            self.japanese_syllables.extend(translation.japanese_syllables)

        # Create indices of english words and japanese syllables
        for translation in translations:
            translation.set_indices(self.english_words, self.japanese_words, self.japanese_syllables)

        # Get colors used in verse
        
        def check_distance(translation1: Translation, translation2: Translation):
            distance = get_euclidean_color_distance(translation1.color, translation2.color)
            if distance == 0:
                # Use another color than these
                used_colors = [it.color for it in translations]

                if translation2.color not in TranslationColors:
                    
                    # Add translations without color to the list
                    global translations_without_color
                    japanese_words = [it.japanese for it in translations_without_color]
                    if translation2.japanese not in japanese_words:
                        translations_without_color.append(translation2)
                    return

                # Get current index
                index = TranslationColors.index(translation2.color)

                # Try other colors until a fitting one is found
                while translation2.color in used_colors:
                    index = (index + 1) % len(TranslationColors)
                    translation2.color = TranslationColors[index]

                # print(self.romaji,": Color distance was too low. Another color has been set.")

        for_each_combination(translations, check_distance)
        for_each_combination(translations, check_distance)
        
    def to_json_dict(self):
        """ Convert verse to a dictionary for serializing. """
        return {
            "japanese": self.romaji,
            "english": self.english,
            "translations": {t.japanese_punctuated: t.english_punctuated for t in self.translations}}
        
    def __repr__(self) -> str:
        return self.romaji
    
    
def save_verses_to_json(verses: list[Verse], filepath: str):
    """ Save verses a json file """
    with open(filepath, "w") as file:
        json.dump([verse.to_json_dict() for verse in verses], file, indent=4) 
    
def load_verses_from_json(filepath: str):
    """ Load verses from a json file. """
    with open(filepath, "r") as file:
        verse_entries = json.load(file)
        verses = []
        
        for verse_entry in verse_entries:
            translation_entries = verse_entry["translations"]
            translations = []
            for japanese, english in translation_entries.items():
                translations.append(Translation(japanese, english))
            verse = Verse(
                verse_entry["japanese"],
                verse_entry["english"],
                translations)
            verses.append(verse)
            
        print_japanese_words_without_color()
        
        return verses
        