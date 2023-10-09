from enum import Enum


class VerseState(Enum):
    Start_Of_Verse = 0
    Within_Word = 1
    Between_Words = 2
    End_Of_Verse = 9
    At_End_Of_Song = 10
    Invalid = 999