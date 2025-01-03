from Gui.SurfaceObject import *
from Gui.SyllableRequest import *
from Japanese.VerseState import *
from Config import *
from Helper import *
from Japanese.BilingualVerse import *
from pygame.font import Font
import pygame
from pygame import *
from Japanese.EnglishJapaneseTranslation import *
from Gui.WhitespaceRequest import *
from WordRenderer import *
from PygameHelper import *
from KaraokeTimestamps import *
from logging import *

allowedSpecialCharacters = [",", "!", "?", "'s"]

infoLoggingEnabled = False


class VerseRenderer(SurfaceObject):
    """Displays a verse in Japanese and in English at once. Colorizes the words when the music progresses."""

    def __init__(
        self,
        screen,
        config: Config,
        verse: BilingualVerse,
        verseIndex: int,
        name: str,
        timestamps: KaraokeTimestamps = None,
    ):
        super().__init__(screen, config.windowWidth, 0.4 * config.windoHeight, name)

        self.isSyllableHighlighted = False
        """ This bool is true after advanceSyllable was called but finishSyllable was not called yet. """

        self.config: Config = config

        self.verse: BilingualVerse = verse
        self.timestamps: KaraokeTimestamps = timestamps

        self.defaultFont = pygame.font.Font(
            self.config.fontPath, 50
        )  # Arbitrary starting font size
        self.defaultFontSize = self.defaultFont.get_height()

        self.verseIndex = verseIndex  # -1 means no verse visible
        """ The index of this verse in the whole song. """

        self.syllableIndex = -1  # -1 means no syllable is highlighted
        """ The index of the current syllable. Means japanese syllable by default. If japanese syllables are missing, english must be used. """

        self.japaneseWidth = 0
        self.englishWidth = 0

        self.highlightedJapaneseRenderers: set[WordRenderer] = set()
        self.highlightedTranslation = None
        """ The currently highlighted translation. This variable is set in drawJapaneseWords(). """

        self.fillPortion = 0
        """ Fill portion of current japanese syllable. """

        self.fillPortionStartingDash = 0
        """ Fill portion of the dash at verse start. """
        self.highlightedRequestByIndex = {}

        self.setup()
        self.requestDraw()

        self.lastAudioTime = None

    def getFittingTranslation(self, englishWordIndex) -> EnglishJapaneseTranslation:
        """Gets the translation in the verse where the english word index matches."""
        for translation in self.verse.translations:
            if translation.english and not translation.englishWordIndices:
                warn("ENGLISH WORD INDICES ARE MISSING.")
            if (
                englishWordIndex in translation.englishWordIndices
                and translation.japaneseSyllableIndices[0] <= self.syllableIndex
            ):
                return translation
        else:
            return None

    def blendIn(self, currentTime, timeOffset=0, callback=None):
        self.info(f"Blending in: {self.verse}")

        if "Taiyou" in self.verse.japaneseWords:
            pass
        for word in self.verse.japaneseWords:
            if "Taiy" in word:
                pass
        self.startBlending(
            0, 350, self.config.fadeInTime + timeOffset, callback, currentTime
        )

    def blendOut(self, currentTime, timeOffset=0):
        self.info(f"Blending out: {self.verse}")
        self.startBlending(
            350, 0, self.config.fadeOutTime + timeOffset, currentTime=currentTime
        )

    @property
    def maxWidthUsingDefaultFont(self):
        """Estimate width of current verse with default font."""
        totalSpaceDistanceJapanese = (
            self.verse.japaneseWordCount
            * self.config.spaceDistanceJapaneseMultiplier
            * self.defaultFontSize
        )
        totalSpaceDistanceEnglish = (
            self.verse.englishWordCount
            * self.config.spaceDistanceEnglishMultiplier
            * self.defaultFontSize
        )
        romajiWidth = (
            measureText(self.verse.romaji, self.defaultFont).width
            + totalSpaceDistanceJapanese
        )
        englishWidth = (
            measureText(self.verse.english, self.defaultFont).width
            + totalSpaceDistanceEnglish
        )
        return max(romajiWidth, englishWidth)

    @property
    def state(self) -> VerseState:
        """Gets the current state in the verse (in dependancy of syllable index and available words)."""
        if self.syllableIndex == -1:
            return VerseState.AtVerseStart
        elif (
            self.syllableIndex == self.dependantSyllableCount - 1
            and not self.isSyllableHighlighted
        ):
            return VerseState.AtVerseEnd
        elif self.syllableIndex < self.dependantSyllableCount:

            if self.japanseIsMissing:
                return VerseState.BetweenWords

            # Go through syllables and shorten the current word by each syllable
            wordIndex = 0
            remainingWord = self.verse.japaneseWords[wordIndex]
            for index, syllable in enumerate(self.verse.japaneseSyllables):
                assert remainingWord.startswith(syllable)
                remainingWord = remainingWord.removeprefix(syllable)

                if index == self.syllableIndex:
                    break

                # If current word is empty, go to next word
                if remainingWord == "":
                    wordIndex += 1
                    remainingWord = self.verse.japaneseWords[wordIndex]

            if remainingWord == "":
                return VerseState.BetweenWords

            return VerseState.WithinWord
        else:
            self.info("Verse state is invalid!")
            return VerseState.Invalid

    @property
    def remainingVerseSyllableCount(self):
        """Gets the count of remaining syllables in the current verse."""
        return self.verse.japaneseSyllableCount - self.syllableIndex

    @property
    def japaneseSyllableCount(self):
        """Gets the count of syllables in the current verse."""
        return self.verse.japaneseSyllableCount

    @property
    def currentJapaneseSyllable(self):
        if self.syllableIndex >= self.verse.japaneseSyllableCount:
            self.info("No current japanese syllable available")
            return ""

        return self.verse.japaneseSyllables[self.syllableIndex]

    def reset(self):
        """Go to start of verse."""
        self.syllableIndex = 0

    def updateConfig(self, config):
        self.config = config
        self.setup()
        self.requestDraw()

    def setup(self):
        """Sets up all configuration (scaling, spacing) for the current verse."""
        self.info("Setting up verse renderer")

        # Calculate scaling factor (to fill the screen nicely) and font sizes
        scale = (
            self.config.textScreenWidth
            * self.config.windowWidth
            / self.maxWidthUsingDefaultFont
        )

        # Japanese font size
        self.fontSizeJapanese = min(
            self.config.maxUnhighlightedFontSize, int(scale * 50)
        )

        # English font size
        self.fontSizeEnglish = int(
            self.fontSizeJapanese * self.config.fontSizeEnglishMultiplier
        )

        # Create fonts
        self.fontJapanese = Font(self.config.fontPath, self.fontSizeJapanese)
        self.fontEnglish = Font(self.config.fontPath, self.fontSizeEnglish)
        self.highlightFontJapanese = Font(
            self.config.highlightFontPath,
            int(self.fontSizeJapanese * self.config.fontSizeHighlightMultiplier),
        )
        self.highlightFontEnglish = Font(
            self.config.highlightFontPath,
            int(self.fontSizeEnglish * self.config.fontSizeHighlightMultiplier),
        )

        self.spaceDistanceRomaji = (
            self.config.spaceDistanceJapaneseMultiplier * self.fontSizeJapanese
        )
        self.spaceDistanceRomajiBetweenWords = (
            self.config.spaceDistanceJapaneseWordMultiplier * self.fontSizeJapanese
        )
        """ The distance (in pixels?) between to TextDisplays in this verse. """
        self.spaceDistanceEnglish = (
            self.config.spaceDistanceEnglishMultiplier * self.fontSizeJapanese
        )
        """ The distance (in pixels?) between to TextDisplays in this verse. """

        # Collect syllable requests
        self.requests = []
        """ The list of requests to draw syllables. """

        # Add - in replay mode
        if self.config.inReplayMode:
            self.requests.append(VerseStartRequest())

        for translation in self.verse.translations:
            for syllableList in translation.syllableLists:
                # Add syllables
                for syllable in syllableList:
                    self.requests.append(SyllableRequest(syllable, translation))
                # Add whitespace
                self.requests.append(WhitespaceRequest())

        # Create variable for syllables requests only
        self.syllableRequests = [
            it for it in self.requests if isinstance(it, SyllableRequest)
        ]

        self.createJapaneseWordRenderers()
        self.createEnglishWordRenderers()

    def createJapaneseWordRenderers(self):
        """Measure total japanese width and create text renderers"""
        self.japaneseWordRenderers: list[WordRenderer] = []
        self.japaneseWidth = 0
        for request in self.requests:
            if isinstance(request, VerseStartRequest):
                self.verseStartWordeRenderer = WordRenderer(
                    self.surface,
                    self.config,
                    self.config.verseStartSign,
                    Transparent,
                    self.fontJapanese,
                    self.highlightFontJapanese,
                )
                self.verseStartWordeRenderer.offset = (self.japaneseWidth, 0)
                self.japaneseWidth += (
                    self.spaceDistanceRomaji + self.verseStartWordeRenderer.width
                )
            elif isinstance(request, SyllableRequest):
                # Create and add renderer
                renderer = WordRenderer(
                    self.surface,
                    self.config,
                    request.syllable,
                    request.translation.color,
                    self.fontJapanese,
                    self.highlightFontJapanese,
                )
                renderer.offset = (self.japaneseWidth, 0)
                self.japaneseWordRenderers.append(renderer)
                # Increment width
                self.japaneseWidth += self.spaceDistanceRomaji + renderer.width
            elif isinstance(request, WhitespaceRequest):
                # Increment width
                self.japaneseWidth += self.spaceDistanceRomajiBetweenWords

    def createEnglishWordRenderers(self):
        """Measure total english width and create text renderers"""
        self.englishWordRenderers = []
        self.englishWidth = 0
        y = self.config.distanceBetweenLinesMultiplier * self.fontSizeJapanese
        for index, word in enumerate(self.verse.englishWords):
            # Create translation, create and add word renderer
            translation = next(
                (it for it in self.verse.translations if it.english == word), None
            )
            renderer = WordRenderer(
                self.surface,
                self.config,
                word,
                translation.color if translation else self.config.defaultHandledColor,
                self.fontEnglish,
                self.highlightFontEnglish,
            )
            renderer.offset = (self.englishWidth, y)
            self.englishWordRenderers.append(renderer)

            # Increment width
            self.englishWidth += self.spaceDistanceEnglish + renderer.width

            if index + 1 < len(self.verse.englishWords):
                nextWord = self.verse.englishWords[index + 1]
                if nextWord in allowedSpecialCharacters:
                    self.englishWidth -= self.spaceDistanceEnglish

    def getTotalHeight(self):
        """Gets the total height in pixels of the two fonts and the space inbetween."""
        return self.fontSizeJapanese * (1 + self.config.distanceBetweenLinesMultiplier)

    @property
    def japanseIsMissing(self):
        return self.verse.japaneseWordCount <= 0

    @property
    def syllableIndexExceededCount(self):
        """Checks if the syllable index is at least as big as the word count. Japanese or (if missing) english word count can be used."""
        return self.syllableIndex >= self.dependantSyllableCount

    @property
    def dependantSyllableCount(self):
        """Gets the count of syllables in the current verse."""
        return (
            self.verse.englishWordCount
            if self.japanseIsMissing
            else self.verse.japaneseSyllableCount
        )

    def advanceSyllable(self) -> bool:
        """Goes to the next syllable or word. Returns true when end is reached."""

        if self.syllableIndexExceededCount:
            self.info("Verse is already finished")
            return

        if self.isSyllableHighlighted:
            self.info(
                f"Syllable {self.currentJapaneseSyllable} is highlighted already. Quitting."
            )
            return

        # Increment syllable
        self.syllableIndex += 1

        self.fillPortion = 0
        self.isSyllableHighlighted = True
        self.requestDraw()

        self.info(f"Highlighting syllable: {self.currentJapaneseSyllable}")

    def finishSyllable(self):
        """Unhighlights the current syllable if unhighlighting is enabled."""

        self.isSyllableHighlighted = False
        self.highlightedTranslation = None

        self.requestDraw()

        self.info(f"Finishing syllable: {self.currentJapaneseSyllable}")

    def draw(self):
        """Resets the surface and draws japanese and english lyrics to it."""

        if not self.drawingIsEnabled:
            return

        self.surface.fill(Transparent)

        self.drawJapanese()
        self.drawEnglish()

    @property
    def drawingIsEnabled(self):
        return self.verse and self.visible

    def drawJapanese(self):
        """Creates syllables requests and uses them later to draw the syllables."""

        if not self.drawingIsEnabled:
            return

        centerX = self.halfWidth - self.japaneseWidth / 2

        # Iterate all syllable requests
        syllableIndex = 0
        highlightedRequest = None
        for request in self.requests:

            # Draw - at verse start
            if (
                isinstance(request, VerseStartRequest)
                and len(self.japaneseWordRenderers) > 0
            ):
                color = self.japaneseWordRenderers[0].filledColor

                self.verseStartWordeRenderer.drawText(
                    False,
                    color,
                    self.config.defaultUnhandledColor,
                    self.fillPortionStartingDash,
                )
                self.verseStartWordeRenderer.drawOnParent((centerX, 0))

            # Draw syllable
            elif isinstance(request, SyllableRequest):

                # Check if highlighted
                if syllableIndex == self.syllableIndex:
                    highlightedRequest = self.syllableRequests[syllableIndex]

                # Get highlighted flag and fill portion
                isHighlighted = (
                    self.isSyllableHighlighted and request == highlightedRequest
                )
                if isHighlighted and self.config.inReplayMode:
                    # Fill portion is between 0 and 1
                    fillPortion = self.fillPortion
                else:
                    # Fill portion is 0 or 1 based on current index
                    fillPortion = 1 if syllableIndex <= self.syllableIndex else 0

                # Get renderer and draw
                renderer: WordRenderer = self.japaneseWordRenderers[syllableIndex]
                renderer.drawText(
                    isHighlighted,
                    request.translation.color,
                    self.config.defaultUnhandledColor,
                    fillPortion,
                )
                renderer.drawOnParent((centerX, 0))

                if isHighlighted:
                    self.highlightedJapaneseRenderers.add(renderer)

                syllableIndex += 1

        self.highlightedTranslation = (
            highlightedRequest.translation
            if highlightedRequest
            else self.highlightedTranslation
        )

    def update(self, audioTime: float):
        """Sets the highlighting of the words in correspondance to the audio time."""
        self.process_blending(audioTime)

        # Update fill portion in replay mode on each update
        if not self.config.inReplayMode or not self.lastAudioTime != audioTime:
            return

        self.lastAudioTime = audioTime

        # Get tones which is in the associated verse
        tonesInVerse = self.timestamps.getTonesWhere(
            lambda tone: tone.verseIndex == self.verseIndex
        )

        verseStartTime = tonesInVerse[0].start
        verseEndTime = tonesInVerse[-1].end

        timeUntilVerseStarts = audioTime - verseStartTime
        dashFillTime = 0.75 * self.config.fadeInTime
        if -dashFillTime < timeUntilVerseStarts:
            # Set fill portion for starting dash
            self.fillPortionStartingDash = getLinearValue(
                timeUntilVerseStarts, (-dashFillTime, 0), (0, 1), 0, 1
            )
            self.requestDraw()

        if audioTime < verseStartTime:
            fillPortion = 0
        elif audioTime > verseEndTime:
            fillPortion = 1
        else:
            # Request redraw if fill portion changes
            fillPortion = self.timestamps.getFillPortion(
                audioTime, 1 if self.fillPortion > 0 else 0
            )

        if self.fillPortion != fillPortion:
            self.fillPortion = fillPortion
            self.requestDraw()
            # info("Fill:", str2(self.fill))

    def drawEnglish(self):
        """Draw all english words."""

        centerX = self.halfWidth - self.englishWidth / 2

        # Iterate all english words indices and draw the word (word variable is used for debugging)
        for index, word in enumerate(self.verse.englishWords):
            fillPortion = 0

            isHighlighted = False

            if self.japanseIsMissing:
                translation = None
                isIndexHighlighted = index == self.syllableIndex
            else:
                translation = self.getFittingTranslation(index)

                isIndexHighlighted = (
                    self.highlightedTranslation is not None
                    and self.highlightedTranslation == translation
                )

                # use Japanese in order to determine highlighting
                if translation:
                    firstIndex = translation.japaneseSyllableIndices[0]
                    lastIndex = translation.japaneseSyllableIndices[-1]

                    # Is or was the japanese translation to this english word already highlighted?
                    japaneseWasHighlighted = firstIndex <= self.syllableIndex
                    isHighlighted = firstIndex <= self.syllableIndex < lastIndex

                    if japaneseWasHighlighted:
                        fillPortion = 1

            # Draw english word
            renderer: WordRenderer = self.englishWordRenderers[index]
            filledColor = (
                translation.color if translation else self.config.defaultHandledColor
            )

            # When japanese is missing, the fill portion specifies the length of the english words.
            # So we can use fill portion here.
            if self.japanseIsMissing:
                englishWasHighlighted = self.syllableIndex >= index
                isHighlighted = self.syllableIndex == index

                if isHighlighted:
                    fillPortion = self.fillPortion
                elif englishWasHighlighted:
                    fillPortion = 1

            renderer.drawText(
                isHighlighted or (self.isSyllableHighlighted and isIndexHighlighted),
                filledColor,
                self.config.defaultUnhandledColor,
                fillPortion,
            )
            renderer.drawOnParent((centerX, 0))

    def __repr__(self):
        return f"VerseDisplay {self.verseIndex}: {self.verse}"

    def info(self, text):
        if infoLoggingEnabled:
            info(text)
