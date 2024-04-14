from Japanese.EnglishJapaneseTranslation import *
from Helper import *
from ColorHelper import *
from Gui.Color import *
from logging import *
from Config import *
from jamdict import Jamdict
import nltk
from nltk.corpus import stopwords
from Japanese.WordDistance import WordDistance
from RomajiToHiragana import romajiToJapanese
from Stopwatch import Stopwatch
import spacy

# This may be neccessary if wordnet is not downloaded on this device
# if True:
#     nltk.download("stopwords")
#     nltk.download("wordnet")

jam = Jamdict("jamdict.db")  # pip install --upgrade jamdict jamdict-data
stopwords = stopwords.words("english")
particles = ["no", "wa"]

lemmatizer = nltk.WordNetLemmatizer()


def remove_text_starting_with(text, starting_with=" ("):
    """Removes text after occurence of text."""
    return text.split(starting_with)[0] if starting_with in text else text


def get_english_meanings(romaji_word, remove_explanation=True):
    """Get the english meanings of the japanese word given in romaji."""
    kana = romajiToJapanese(romaji_word)

    result = jam.lookup(kana)

    meanings = [
        gloss.text
        for name in result.entries
        for sense in name.senses
        for gloss in sense.gloss
    ]

    if remove_explanation:
        shortened_meanings = [
            remove_text_starting_with(meaning) for meaning in meanings
        ]
        return shortened_meanings
    else:
        return meanings


def generate_ai_translations(
    romaji: str, english: str, similarity_treshold=0.3
) -> list[EnglishJapaneseTranslation]:
    """Generates translation objects that link words of Japanese/Romaji with words in English by using semantic similarity."""
    if not romaji or not english:
        return []

    translations = []

    romaji_words = remove_nonletters(romaji).split()

    # Skip particles
    romaji_words = [word for word in romaji_words if word not in particles]
    # english_words = remove_nonletters(self.english).split()
    # english_words = [lemmatizer.lemmatize(word) for word in english_words]

    # Skip stopwords
    # english_words = [it for it in english_words if it not in stopwords]

    for romaji_word in romaji_words:

        # Get english meanings of romaji word
        meanings = get_english_meanings(romaji_word)
        # meanings = [lemmatizer.lemmatize(meaning) for meaning in meanings]
        # if meanings:
        #     info(
        #         f"{romaji_word} has these meanings:\n- "
        #         + join_list(meanings, "\n- ", lambda sense: str(sense))
        #     )
        watch = Stopwatch()
        if romaji_word == "kimi":
            pass
        distance = WordDistance.get_closest_word_distance(meanings, english)
        # watch.info(f"TIME needed: {romaji}")
        english_term = "UNDEFINED"
        if distance:
            if distance.similarity > similarity_treshold:
                english_term = distance.other_term
            else:
                # Adding placeholder translation
                # info(f"Not similar enough: {distance}")
                english_term = f"MEANINGS: {join_string(meanings)}"
        else:
            english_term = "NO_MATCH"
        translation = EnglishJapaneseTranslation(romaji_word, english_term)
        translations.append(translation)
        info(f"New translation: {translation} ({distance})")
    return translations


def getJapaneseSentenceStructure(kana: str):
    # Execute this this in cmd once: python -m spacy download ja_core_news_sm
    nlp = spacy.load("ja_core_news_sm")
    words = nlp(kana)

    for word in words:
        print(word, word.pos_, word.tag_, sep="\t")
