from Japanese.EnglishJapaneseTranslation import EnglishJapaneseTranslation


class SyllableRequest:
    """Contains the syllable to render and the translation."""

    def __init__(self, syllable: str, translation: EnglishJapaneseTranslation):
        self.syllable = syllable
        self.translation = translation

    def __repr__(self) -> str:
        return "Request: " + str(self.syllable)
