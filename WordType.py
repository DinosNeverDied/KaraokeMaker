from enum import Enum


class WordType(Enum):
    Subject = 0
    Object = 1
    Verb = 2
    Adjective = 3
    Adverb = 4
    Pronoun = 5  # he, she, they
    Preposition = 6  # at, inside
    Conjunction = 7  # and/or/when/while
    Articels = 8  # the/a/an
    Interjection = 9  # oh/wow
    Vocative = 10  # Nilsi, geh mir nich aufn Sack
    Particle = 11
    Specification = 12
    Possession = 13
    Undefined = 99
