from enum import Enum


class VerseState(Enum):
    AtVerseStart = 0
    WithinWord = 1
    BetweenWords = 2
    AtVerseEnd = 9
    AtSongsEnd = 10
    Invalid = 999
