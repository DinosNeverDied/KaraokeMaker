import threading
import threading
import pygame
from pygame.locals import *
import os
from os import path
from Gui.Button import Button
from Config import Config
from PygameHelper import bringWindowToForeground
from Japanese.VerseState import VerseState
from Gui.Waveform import Waveform
from VerseRenderer import *
from Helper import *
from pygame.font import Font
from AudioHelper import *
from KaraokeTimestamps import *
from logging import *
from pathlib import Path

audioTrack = pygame.mixer.music

infoLoggingEnabled = False


class KaraokerMaker:

    def monitor_audio(self):
        """Thread function to monitor and pause audio if it runs ahead of game time."""
        while self.running:
            startTime = time.time()

            time.sleep(0.5 / self.fps)  # Small delay to reduce CPU usage

            internalAudioPos = 0.001 * audioTrack.get_pos()
            distance = abs(self.internalAudioPos - internalAudioPos)
            if distance > 2 / self.fps:
                print(
                    f"There is a jump of {str3(distance)}. Jumping back to {str3(self.referenceTime)}"
                )
                self.jumpToAudioPosition(self.referenceTime)
            self.internalAudioPos = internalAudioPos

            # Add time of playing
            if pygame.mixer.music.get_busy():
                self.audioTime += time.time() - startTime
                # print(f"self.audioTime  = {self.audioTime }")

    def forwardOrRewindAudio(self, deltaSeconds: float):
        """Jumps the given time delta in the music."""
        # All times are given in seconds
        newPosition = max(0, self.audioTime + deltaSeconds)
        self.jumpToAudioPosition(newPosition)
        # music.rewind()

    def jumpToAudioPosition(self, newPosition: float):
        # If playing
        if pygame.mixer.music.get_busy():
            oldPosition = self.audioTime
            audioTrack.set_pos(newPosition)
            self.audioTime = newPosition

            self.info(
                f"Jumped in music from {str3(oldPosition)} to {str3(newPosition)} EIG {str3(self.audioTime)}"
            )
        else:
            audioTrack.rewind()
            audioTrack.play(0, newPosition)

    def __init__(self):
        self.fps = 30
        self.audioTime = 0
        self.internalAudioPos = 0

        Stopwatch.Start()

        # Setup pygame
        pygame.init()
        pygame.mixer.init()
        pygame.display.set_icon(pygame.image.load("ChannelIcon/Karaoke-32x32.png"))
        self.clock = pygame.time.Clock()

        # Get the root directory and config
        scriptDirectory = os.path.dirname(os.path.abspath(__file__))
        self.rootDirectory = Path(scriptDirectory).parent.absolute()

        self.configPath = path.join(self.rootDirectory, "config.json")
        self.config = Config(self.configPath)
        self.projectDirectory = path.join(
            self.rootDirectory, "VideoProduction", self.config.currentProjectFolder
        )

        self.keysDown = []

        Stopwatch.Info("INFOTIME: started")

        # Load verses
        self.verses = loadVersesFromJson(
            path.join(self.projectDirectory, "Verses.json"), False, self.config
        )

        Stopwatch.Info("INFOTIME: loaded verses")

        self.lastTone = None
        self.isFKeyDown = False
        """ Keeping f pressed will advance through syllable in high tempo. """
        """ The current time in the audio file in seconds. """
        self.highlightedTranslation = None
        self.buttons: list[Button] = []

        # Setup filewatcher
        self.configChangeTimestamp = os.stat(self.configPath).st_mtime
        self.configChangeCheckingEnabled = True

        # Reset origin state
        self.reset()

        Stopwatch.Info("INFOTIME: resetted")

        self.play()
        self.jumpToAudioPosition(0)

        # Start pygame loop
        self.running = True
        threading.Thread(target=self.monitor_audio, daemon=True).start()
        while self.running:
            timeAtLoopStart = time.time()
            self.handleEvents()
            self.update()
            self.draw()
            pygame.display.update()
            self.clock.tick(self.fps)
            if pygame.mixer.music.get_busy():
                self.referenceTime += 1 / self.fps
                # self.referenceTime += time.time() - timeAtLoopStart
                # print(f"self.referenceTime  = {self.referenceTime }")

            # # # self.info(f"{self.timePlayingSinceLastJump} vs {audioTrack.get_pos() / 1000}")
            # # If audio time does not match reference time, jump to reference time
            # if abs(self.referenceTime - self.audioTime) > 0.100:
            #     self.jumpToAudioPosition(self.referenceTime)
            #     print("JUMP")

    @property
    def previousVerseRenderer(self) -> VerseRenderer:
        return (
            self.verseRenderers[self.verseIndex - 1]
            if self.verseIndex - 1 >= 0
            else None
        )

    @property
    def verseRenderer(self) -> VerseRenderer:
        return (
            self.verseRenderers[self.verseIndex]
            if self.verseIndex < len(self.verseRenderers)
            else None
        )

    @property
    def nextVerseRenderer(self) -> VerseRenderer:
        return (
            self.verseRenderers[self.verseIndex + 1]
            if self.verseIndex + 1 < len(self.verseRenderers)
            else None
        )

    @property
    def verseToBlendIn(self) -> VerseRenderer:
        return (
            self.verseRenderers[self.verseIndexToBlendeIn]
            if self.verseIndexToBlendeIn < len(self.verseRenderers)
            else None
        )

    @property
    def inReplayMode(self) -> bool:
        return self.config.inReplayMode

    @property
    def inRecordMode(self) -> bool:
        return not self.config.inReplayMode

    @inReplayMode.setter
    def inReplayMode(self, value):
        self.config.inReplayMode = value

    def reset(self, reloadConfig=True):
        """Initializes or resets almost anything. Needed for the "restart" button."""
        # Load config
        if reloadConfig:
            self.config = Config(self.configPath)
            self.info(f"Reloaded config with replay mode = {self.config.inReplayMode}")

        # Get the paths
        audioPath = path.join(self.projectDirectory, "Audio.mp3")
        self.timestampPath = path.join(self.projectDirectory, "Timestamps.json")

        if self.config.audioSpeed != 1:
            audioPath = returnMp3WithChangedTempo(audioPath, self.config.audioSpeed)

        self.setSizeAndBackground()

        # Load audio
        audioTrack.load(audioPath)
        self.audioLength = pygame.mixer.Sound(audioPath).get_length()

        self.updateVolume()
        self.jumpToAudioPosition(self.config.audioStartingTime)

        self.referenceTime = self.config.audioStartingTime
        """ This time runs continuously while the main loop is running. This is used to detects when the application enters break mode. """

        # Setup waveform
        if self.config.waveformEnabled:
            self.waveform = Waveform(self.screen, self.config, audioPath, 5)

        self.verseIndex = 0
        self.verseIndexToBlendeIn = 1

        # Load or create timestamps
        if self.inReplayMode:
            self.timestamps = KaraokeTimestamps.load(
                getAbsolutePath(self.timestampPath)
            )
            if self.timestamps.tone_count == 0:
                self.config.inReplayMode = False
                self.config.save()
            else:
                self.timestamps.improve(self.verses)
        else:
            self.timestamps = KaraokeTimestamps()

        # Create verse renderers
        self.verseRenderers: list[VerseRenderer] = []
        for index, verse in enumerate(self.verses):
            if index < self.config.startingVerseIndex:
                continue

            verseRenderer = VerseRenderer(
                self.screen,
                self.config,
                verse,
                index,
                "Verse" + str(index),
                self.timestamps,
            )
            verseRenderer.offset = (
                0,
                (
                    self.config.windoHeight
                    - self.config.textDistanceFromBorder
                    - verseRenderer.getTotalHeight()  # Bottom
                    if index % 2 == 0
                    else self.config.textDistanceFromBorder
                ),
            )  # Top
            # To do: set pos in config
            verseRenderer.visible = False
            self.verseRenderers.append(verseRenderer)
        self.verseRenderers[0].visible = True

        # Reset buttons
        self.buttons.clear()
        if self.config.showButtons:
            buttonFont = Font(self.config.fontPath, 16)
            buttonWidth = 140
            x = 0

            def addButton(text, on_click) -> Button:
                nonlocal x
                button = Button(
                    text,
                    buttonFont,
                    on_click,
                    position=(x, 0),
                    size=(buttonWidth, 30),
                )
                self.buttons.append(button)
                x += buttonWidth + 10

                button.visible = self.config.showUi

                return button

            self.buttonToRestart = addButton("Restart", self.reset)
            self.buttonOpeningConfig = addButton(
                "Open config", lambda: os.startfile(self.configPath)
            )
            self.buttonToPlay = addButton("Pause", self.playOrPause)
            self.buttonToMute = addButton(
                "Mute" if self.config.soundEnabled else "Unmute", self.muteOrUnmute
            )
            self.buttonToChangeMode = addButton(
                (
                    "Go to record mode"
                    if self.config.inReplayMode
                    else "Go to replay mode"
                ),
                self.toggleMode,
            )
            self.buttonToSaveTimestamps = addButton(
                "Save timestamps",
                lambda: self.saveTimestamps(),
            )
            self.buttonToChangeSpeed = addButton("Speed (1x)", self.changeSpeed)
            self.buttonToShowUi = addButton(
                "Show ui (rightclick)", self.changeUiVisivility
            )

        bringWindowToForeground()
        self.set_window_caption()

        if self.config.soundEnabled:
            audioTrack.play()

    def saveTimestamps(self):
        self.timestamps.save(self.timestampPath)

    def playOrPause(self):
        if self.buttonToPlay.text == "Play":
            self.play()
        else:
            self.pause()

    def play(self):
        audioTrack.unpause()
        self.buttonToPlay.text = "Pause"

    def pause(self):
        audioTrack.pause()
        self.buttonToPlay.text = "Play"

    def toggleMode(self):
        """Change between replay and record mode."""
        self.configChangeCheckingEnabled = False

        if self.config.inReplayMode:
            self.config.inReplayMode = False
            self.buttonToChangeMode.text = "Go to replay mode"
        else:
            self.config.inReplayMode = True
            self.buttonToChangeMode.text = "Go to record mode"

        self.config.save()
        self.reset()

        self.configChangeCheckingEnabled = True

    def muteOrUnmute(self):
        if self.buttonToMute.text == "Unmute":
            # Start playing if not started yet
            if audioTrack.get_pos() == -1:
                audioTrack.play()
            self.config.soundEnabled = True
            self.buttonToMute.text = "Mute"
        else:
            self.config.soundEnabled = False
            self.buttonToMute.text = "Unmute"
        self.config.save()
        self.updateVolume()

    def changeSpeed(self):
        if self.buttonSpeedText == "Speed (1x)":
            self.buttonSpeedText = "Speed (2x)"
            self.config.audioSpeed = 2
        else:
            self.buttonSpeedText = "Speed (1x)"
            self.config.audioSpeed = 1
        self.config.save()

    def changeUiVisivility(self):
        self.config.showUi = not self.config.showUi

        self.config.save()
        self.reset()

    def setSizeAndBackground(self):
        """Set the size of the applciation and the background."""
        self.windowSize = (self.config.windowWidth, self.config.windoHeight)
        self.screen = pygame.display.set_mode(
            self.windowSize
        )  # Set the window dimensions
        imagePath = path.join(self.projectDirectory, "Background.png")
        if not os.path.exists(imagePath):
            imagePath = path.join(self.projectDirectory, "Background.jpg")
        self.backgroundImage = pygame.transform.scale(
            pygame.image.load(imagePath), self.windowSize
        )
        self.backgroundImage.set_alpha(self.config.backgroundAlpha)

    def updateVolume(self):
        """Updates the pygame sound volume with the config sound settings."""
        audioTrack.set_volume(
            self.config.audioVolume if self.config.soundEnabled else 0
        )

    def checkForConfigChange(self):
        """Checks if the change timestamp of the config.json changed, e.g. when self.config.save() was called."""
        stamp = os.stat(self.configPath).st_mtime
        if self.configChangeCheckingEnabled and stamp != self.configChangeTimestamp:
            self.configChangeTimestamp = stamp

            self.info("Config changed. Reloading config.")
            self.reloadConfig()

    def reloadConfig(self):
        """Reloads the config from the path and applies it (soft reset)."""
        self.config = Config(self.configPath)
        self.setSizeAndBackground()
        for renderer in self.verseRenderers:
            renderer.updateConfig(self.config)
        audioTrack.set_volume(
            self.config.audioVolume if self.config.soundEnabled else 0
        )

    @property
    def audioTimeWithDelay(self):
        """Add small offset for more perfect alignment due to human reaction time of annotator."""
        return self.audioTime + (self.config.replayDelay if self.inReplayMode else 0)

    def set_window_caption(self):
        pygame.display.set_caption(
            f"Karaoke Maker {str3(self.audioTime)} / {str3(self.referenceTime)}"
        )

    def update(self):
        """All logic before drawing here"""
        self.set_window_caption()

        if self.inReplayMode:
            time = self.audioTimeWithDelay * self.config.audioSpeed
            if self.timestamps.timeExceedsStartTimestamp(time):
                self.advanceSyllable()
            if self.timestamps.timeExceedsEndTimestamp(time):
                self.unhighlightSyllable()

        self.checkForConfigChange()

        self.checkBlendVerseIn()

        if self.previousVerseRenderer:
            self.previousVerseRenderer.update(self.audioTimeWithDelay)
        if self.verseRenderer:
            self.verseRenderer.update(self.audioTimeWithDelay)
        if self.nextVerseRenderer:
            self.nextVerseRenderer.update(self.audioTimeWithDelay)

        if self.isFKeyDown and self.inRecordMode:
            self.advanceSyllable()
            self.unhighlightSyllable()

    def draw(self):
        """All drawing here."""
        # Reset the screen to black
        self.screen.fill(Black)

        # Draw background
        self.screen.blit(
            self.backgroundImage, (0, 0)
        )  # Use (0, 0) to position it at the top-left corner

        # Draw buttons
        for button in self.buttons:
            button.draw(self.screen)

        # Draw the waveform
        if self.config.waveformEnabled:
            self.waveform.draw(self.audioTime)
            self.waveform.drawOnParent(
                (0, self.config.windoHeight - self.waveform.height)
            )

        # Draw verses
        if self.previousVerseRenderer and self.previousVerseRenderer.visible:
            self.previousVerseRenderer.draw()
        if self.verseRenderer:
            self.verseRenderer.drawIfRequested()
        if self.nextVerseRenderer:
            self.nextVerseRenderer.drawIfRequested()

        # Draw verses on parent
        if self.previousVerseRenderer:
            self.previousVerseRenderer.drawOnParent()
        if self.verseRenderer:
            self.verseRenderer.drawOnParent()
        if self.nextVerseRenderer:
            self.nextVerseRenderer.drawOnParent()

    def handleEvents(self):
        """Handle events/input."""
        for event in pygame.event.get():
            if event.type == QUIT:
                self.running = False
            elif event.type in [MOUSEBUTTONDOWN, MOUSEBUTTONUP]:
                self.processMouseInput(event.button, event.type, event.pos)
            elif event.type in [KEYDOWN, KEYUP]:
                self.processKeyInput(event.key, event.type)

    def processMouseInput(self, button, type, position):
        # Mouse down
        if type == MOUSEBUTTONDOWN:
            if button == 1:  # Leftclick
                # Check if button was clicked and return
                for button in self.buttons:
                    if button.checkClick(position):
                        return

                if self.inRecordMode:
                    # Clicking highlights syllable..
                    self.advanceSyllable()
                else:
                    # .. or it toggles pause
                    self.playOrPause()

            elif button == 2:
                # Middle mouse click resets
                self.reset()

            elif button == 3:
                # Rightclick hides ui
                self.changeUiVisivility()

            # elif button == 4: # Mouse scroll up
            elif button == 5:
                # Mouse scroll down
                if self.inRecordMode:
                    self.advanceSyllable()
        # Mouse up
        elif type == MOUSEBUTTONUP:
            if button == 1:  # Leftclick up
                # Return when button was clicked
                for button in self.buttons:
                    if button.checkCollission(position):
                        return
                if self.inRecordMode:
                    self.unhighlightSyllable()

    def processKeyInput(self, key, type):
        # Key down
        if type == KEYDOWN:
            self.keysDown.append(key)
            if key == K_r:
                # R = Record mode will be enabled
                self.config.inReplayMode = True
                self.config.showButtons = False
                self.configChangeCheckingEnabled = False
                self.config.save()
                self.configChangeCheckingEnabled = True
                self.reset()
            if key == K_ESCAPE:
                # Escape = Close application
                self.running = False
            if key == K_SPACE:
                self.playOrPause()
            if key in [K_y, K_x]:
                # if K_y not in self.keys_down and K_x not in self.keys_down:
                # X or y will advance the syllable
                if self.inRecordMode:
                    if self.verseRenderer.isSyllableHighlighted:
                        self.unhighlightSyllable()
                    self.advanceSyllable()
            if key == K_LEFT:
                self.forwardOrRewindAudio(-2)
            if key == K_RIGHT:
                self.forwardOrRewindAudio(2)

            if key == K_r:
                self.reset()

            if key == K_s:
                self.saveTimestamps()

            if key == K_f:
                self.isFKeyDown = True
            #     if self.in_record_mode:
            #         current_renderer = self.current_renderer
            #         while current_renderer == self.current_renderer and self.current_renderer.remaining_verse_syllable_count > 1:
            #             self.highlight_syllable()
            #             if self.current_renderer:
            #                 self.unhighlight_syllable()
        # Key up
        if type == KEYUP:
            self.keysDown.remove(key)
            if key in [K_y, K_x]:
                if self.inRecordMode:
                    self.unhighlightSyllable()
            if key == K_f:
                self.isFKeyDown = False

    def advanceSyllable(self):
        """Highlights the next syllable."""

        if not self.verseRenderer:
            return

        if self.verseRenderer.isSyllableHighlighted:
            self.info("Syllable is highlighted already. Unhighlighting.")
            self.unhighlightSyllable()

        if self.verseRenderer.state == VerseState.AtVerseEnd:
            self.advanceVerse()

        self.lastHighlightTime = self.audioTimeWithDelay

        self.verseRenderer.advanceSyllable()

        if self.config.waveformEnabled:
            self.waveform.markerTimes.append(self.audioTime)

    def unhighlightSyllable(self):
        """Unhighlights the current syllable."""

        if not self.verseRenderer:
            return

        # Append timestamp in record mode
        if not self.config.inReplayMode:
            self.timestamps.append(
                self.lastHighlightTime,
                self.audioTime,
                self.verseRenderer.verseIndex,
                self.verseRenderer.syllableIndex,
                self.verseRenderer.currentJapaneseSyllable,
            )

        self.verseRenderer.finishSyllable()

        self.info(f"State: {self.verseRenderer.state}")
        # When reached end of verse, blend out current verse and set visible next verse
        if self.verseRenderer.state == VerseState.AtVerseEnd:
            self.advanceVerse()

    def advanceVerse(self):
        """Blends out the current verse and increments the verse index."""
        self.verseRenderer.blendOut(
            self.audioTime, self.verseRenderer.verse.longerFadeOutSeconds
        )

        self.verseIndex += 1

        if self.verseRenderer:
            self.info(
                f"\nCurrent VerseDisplay: {self.verseRenderer.verse} (index={self.verseIndex})"
            )

    def checkBlendVerseIn(self):
        """May blend in the next verse if its available."""

        # Make next renderer visible if its verse starts soon
        if self.verseToBlendIn:
            if self.inReplayMode:
                # Replay mode: Advance short time before next verse starts
                tone = self.timestamps.getToneWhere(
                    lambda tone: tone.verseIndex == self.verseToBlendIn.verseIndex
                )
                if tone:
                    if tone != self.lastTone:
                        self.info(f"Next start: {tone}")
                        self.lastTone = tone
                    timeToNextVerse = tone.start - self.audioTimeWithDelay
                    # self.info("time to next verse:", time_to_next_verse)x
                    if timeToNextVerse < self.config.fadeInTime:
                        self.info("Blending in: " + str(self.nextVerseRenderer.verse))
                        self.verseToBlendIn.blendIn(self.audioTime)
                        self.verseIndexToBlendeIn += 1
            else:
                # Record mode: Advance at third last syllable
                if (
                    self.verseRenderer
                    and self.verseRenderer.remainingVerseSyllableCount <= 3
                    and self.nextVerseRenderer
                ):
                    if not self.nextVerseRenderer.visible:
                        self.info("Blending in: " + str(self.nextVerseRenderer.verse))
                        self.nextVerseRenderer.blendIn(self.audioTime)

    def info(self, text):
        if infoLoggingEnabled:
            info(text)
