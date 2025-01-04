from Python.AudioHelper import info, str3, time
from Python.Config import Config
from Python.Helper import info, str3, time
from Python.KaraokeTimestamps import Config, info, str3, time
from Python.VerseRenderer import Config, info, pygame, str3, time


import pygame


import threading
from logging import info


class AudioTrack:
    """Helps with playing a pygame audio file."""

    @property
    def correctedSecondsInAudio(self):
        """Add small offset for more perfect alignment due to human reaction time of annotator."""
        return self.secondsInAudio + (
            self.config.replayDelay if self.config.inReplayMode else 0
        )

    def __init__(self, config: Config):
        self.config = config
        self.music = pygame.mixer.music
        self.secondsInAudio = 0
        """ Time of the audio track in seoncds"""
        self.lastPosition = 0

        threading.Thread(target=self.monitor_audio, daemon=True).start()

    def updateVolume(self, config):
        """Updates the pygame sound volume with the config sound settings."""
        self.music.set_volume(config.audioVolume if config.soundEnabled else 0)

    def load(self, audioPath: str, config: Config):
        # Load audio
        self.music.load(audioPath)
        self.audioLength = pygame.mixer.Sound(audioPath).get_length()

        self.updateVolume(config)
        self.jumpToAudioPosition(config.audioStartingTime)

    def playIf(self):
        # Start playing if not started yet
        if self.music.get_pos() == -1:
            self.music.play()

    def play(self):
        self.music.unpause()

    def pause(self):
        self.music.pause()

    def getAudioPosition(self):
        """Returns internal time since playing (not in total) in seconds."""
        return 0.001 * self.music.get_pos()

    def monitor_audio(self):
        """Thread function to monitor and pause audio if it runs ahead of game time."""
        while True:
            startTime = time.time()

            time.sleep(0.001)  # Small delay to reduce CPU usage

            # Check if position changed a lot due to hitting a breakpoint. If so, reset by the distance
            newPosition = self.getAudioPosition()
            distance = self.lastPosition - newPosition
            print("Dist = " + str(distance))
            if newPosition > 0 and abs(distance) > 2 / self.config.fps:
                self.jumpToAudioPosition(self.secondsInAudio + distance)
            else:
                self.lastPosition = newPosition

            # Add time of playing
            if pygame.mixer.music.get_busy():
                self.secondsInAudio += time.time() - startTime

    def forwardOrRewindAudio(self, deltaSeconds: float):
        """Jumps the given time delta in the music."""
        newPosition = max(0, self.secondsInAudio + deltaSeconds)
        self.jumpToAudioPosition(newPosition)

    def jumpToAudioPosition(self, newTime: float):
        # Use another jumping method if music is playing
        if pygame.mixer.music.get_busy():
            oldTime = self.secondsInAudio
            self.music.set_pos(newTime)
            self.secondsInAudio = newTime

            info(f"Setting audio from {str3(oldTime)} to {str3(newTime)}")
        else:
            self.music.rewind()
            self.music.play(0, newTime)

        self.lastPosition = self.getAudioPosition()
