import json
from logging import *
from Helper import *
from varname import nameof


class Config:
    """Config of the KaraokeMakerGui"""

    def __init__(self, jsonPath):
        self.jsonPath = jsonPath
        """ The path of the json when save() is called."""

        self.fps: float = 30
        self.videoOutputPath: str = "Output.mp4"
        self.fontPath: str = "Font/NotoSans-Light.ttf"
        self.highlightFontPath: str = "Font/NotoSans-Bold.ttf"
        self.fontSize: int = 40
        self.fontSizeHighlightMultiplier: float = 1.1
        self.fontSizeEnglishMultiplier: float = 0.85
        self.textScreenWidth: float = 0.7  # 1 = full width
        self.maxUnhighlightedFontSize: int = 100
        self.spaceDistanceJapaneseMultiplier: float = 0.15
        self.spaceDistanceJapaneseWordMultiplier: float = 0.22
        self.spaceDistanceEnglishMultiplier: float = 0.2
        self.distanceBetweenLinesMultiplier: float = 1.1
        self.textDrawingHeightPortion: float = 0.7
        self.soundEnabled: bool = True
        self.audioVolume: float = 1.0
        self.audioPath: str = "The Cruel Angel's Thesis.mp3"
        self.currentProjectFolder: str = "CruelsAngleThesis"
        self.windowWidth: int = 1920
        self.windoHeight: int = 1080
        self.backgroundAlpha: int = 128
        self.textDistanceFromBorder: int = 200
        self.showUi: bool = False
        self.showButtons: bool = False
        self.waveformEnabled: bool = False
        self.verseStartSign: str = "—"
        self.color_distance_from_white: bool = True
        self.startingVerseIndex: int = 0
        self.immediatelyHighlightFirstSyllable: bool = True
        self.inReplayMode: bool = False
        self.replayDelay: float = 0.500
        self.audioSpeed: float = 1
        self.audioStartingTime: float = 0
        self.fadeInTime: int = 2
        """ The time it needs until a verse becomes fully opaque. """
        self.fadeOutTime: int = 2
        self.maxVerseCount: int = 1
        self.defaultHandledColor: tuple = Gray
        self.defaultUnhandledColor: tuple = White

        if jsonPath:
            self.load(jsonPath)

    def load(self, jsonPath):
        """Set attributes by using the dictionary from the specified json path."""
        try:
            with open(jsonPath, "r", encoding="utf-8") as file:
                value_by_name: dict[str, object] = json.load(file)
                for name, value in value_by_name.items():
                    # if name == ""
                    setattr(self, name, value)
                pass
        except FileNotFoundError:
            info(f"Config could not be loaded: {jsonPath}")

    def save(self):
        """Creates a dictionary from class attributes and saves it as json."""
        value_by_name = {
            attr_name: getattr(self, attr_name)
            for attr_name in dir(self)
            if not callable(getattr(self, attr_name))
            and not attr_name.startswith("__")
            and not attr_name == nameof(self.jsonPath)
        }

        with open(self.jsonPath, "w", encoding="utf-8") as file:
            json.dump(value_by_name, file, indent=4)
