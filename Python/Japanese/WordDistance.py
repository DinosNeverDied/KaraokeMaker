from nltk.corpus import wordnet
from logging import *
from nltk.corpus.reader.wordnet import Synset
from Helper import *

from nltk.stem import PorterStemmer
from nltk.corpus import wordnet
import nltk
import spacy

stemmer = PorterStemmer()
lemmatizer = nltk.WordNetLemmatizer()

# Word similarity is pretty high for some stopwords.
# For instance "natural elements" and "the" have 0.564 similarity
stopwords = ["a", "an", "the"]

# Load the English model
# Use this in cmd to download the mdel: # python -m spacy download en_core_web_md
spacy_model = spacy.load("en_core_web_md")


class WordDistance:
    """Contains two terms and their semantic similarity from -1 to 1."""

    def __init__(self, term: str, other_term: str, similarity):
        self.term = term
        self.other_term = other_term
        self.similarity = similarity

    def __str__(self):
        return f"{self.term} - {self.other_term}: {self.similarity:.3f}"

    def __repr__(self):
        return self.__str__()

    @staticmethod
    def get_closest_word_distance(
        meanings: list[str], sentence: str, lemmatize=True
    ) -> "WordDistance":
        """Creates a list of WordDistance objects with the semantic similarity between each pair of English words."""
        if not meanings:
            return None

        distances = []

        sentence = sentence.lower()

        words = remove_nonletters(sentence).split()
        if lemmatize:
            words = [lemmatizer.lemmatize(word) for word in words]
        words = set([word for word in words if word not in stopwords])

        # Add grouped verbs additionally, e.g. "head out"
        verb_phrases = group_verb_phrases(sentence)
        for phrase in verb_phrases:
            words.add(phrase)

        # if lemmatize:
        #     other_words = [lemmatizer.lemmatize(word) for word in other_words]

        # Calculate the semantic distance between words
        for meaning in meanings:
            if lemmatize:
                meaning = lemmatizer.lemmatize(meaning)

            meaning_parts = meaning.split()

            if meaning in words:
                distances.append(WordDistance(meaning, meaning, 1))

            # for phrase in verb_phrases:
            #     distance = WordDistance(meaning, phrase, 1)
            #     distances.append(distance)

            for word in words:
                if meaning == "you" and word == "your":
                    pass
                # if lemmatize:
                #     other_word = lemmatizer.lemmatize(other_word)
                # Are words same?
                if word == meaning:
                    distances.append(WordDistance(meaning, word, 1))
                # Is other word part of meaning
                elif word in meaning_parts:
                    if all(part in words for part in meaning_parts):
                        # Other words cover all meaning parts
                        distances.append(WordDistance(meaning, meaning, 1))
                        info(f"Full coverage of {meaning}")
                    else:
                        # Compare meaning with multiple words, e.g. other_word = out, meaning = coming out
                        pass
                    pass
                # Add to list if distance is not None
                elif similarity := WordDistance.get_semantic_similarity(meaning, word):
                    distances.append(WordDistance(meaning, word, similarity))

        if distances:
            distances = sorted(distances, key=lambda x: x.similarity, reverse=True)

            closest_distance: WordDistance = max(
                distances, key=lambda mapping: mapping.similarity
            )
            # info(f"Winner: {closest_distance}")

            return closest_distance
        else:
            return None

    @staticmethod
    def get_semantic_similarity(term1, term2):
        """Also works for composited terms."""
        similarity = spacy_model(term1).similarity(spacy_model(term2))
        return similarity

    @staticmethod
    def get_semantic_similarity_for_single_words(word1, word2):
        """Only works for single words."""
        synsets1 = wordnet.synsets(word1)
        synsets2 = wordnet.synsets(word2)

        if synsets1 and synsets2:
            # Get the first synset of each word (most common meaning)
            synset1: Synset = synsets1[0]
            synset2: Synset = synsets2[0]

            # Calculate the semantic similarity between the two synsets
            similarity = synset1.path_similarity(synset2)

            return similarity
        else:
            return None


def group_verb_phrases(sentence):
    """
    "Head out with the smile of an Angel."
    will be converted to
    "Head out with"
    """
    # Process the sentence
    doc = spacy_model(sentence)

    # Initialize list to store grouped verb phrases
    grouped_phrases = []

    # Iterate through tokens to identify verb phrases
    for token in doc:
        if token.pos_ == "VERB":
            # Initialize list to store tokens in the verb phrase
            verb_phrase_tokens = [token]

            # Check for particles or prepositions associated with the verb
            for child in token.children:
                if child.dep_ in ("prt", "prep"):
                    verb_phrase_tokens.append(child)

            # Combine tokens into a single string
            verb_phrase = " ".join([token.text for token in verb_phrase_tokens])

            # Add grouped verb phrase to the list
            grouped_phrases.append(verb_phrase)

    return grouped_phrases
