import time
from logging import *


class Stopwatch:
    """Create a watch to start a measure. Get elapsed seconds with "elapsed" or print them with "info()"."""

    @staticmethod
    def Start():
        staticWatch.restart()

    @staticmethod
    def Stop():
        staticWatch.stop()

    @staticmethod
    def Info(text=""):
        staticWatch.info(text)

    @staticmethod
    def Restart():
        staticWatch.restart()

    def __init__(self):
        """Creates a stopwatch."""
        self.restart()

        # Set same documentation.
        Stopwatch.info.__doc__ = "bla" + self.info.__doc__

    def restart(self):
        """Sets start time to current time and resets end time."""
        self.startTime = time.time()
        """ Time since creation or last restart. """
        self.stopTime = self.startTime
        """ Time since creation or last stop. """
        self.infoTime = self.startTime
        """ Time since creation, restart or last info method. """

    def stop(self):
        """Sets end time for use in elapsed_since_stop()."""
        if not self.stopTime:
            self.stopTime = time.time()

    @property
    def elapsed_time(self):
        """Gets elapsed time since start in seconds."""
        return time.time() - self.startTime

    @property
    def elapsedStoptime(self):
        """Gets elapsed time since stop in seconds."""
        return self.stopTime - self.startTime

    @property
    def elapsedInfoTime(self):
        """Gets elapsed time since stop in seconds."""
        return self.infoTime - self.startTime

    @property
    def elapsedTimeString(self):
        """Gets elapsed time since start in seconds with unit attached."""
        return f"{self.elapsed_time:.3f} s"

    @property
    def elapsedStoptimeString(self):
        """Gets elapsed time since stop in seconds with unit attached"""
        return f"{self.elapsedStoptime:.3f} s"

    @property
    def elapsedInfotimeString(self):
        """Gets elapsed time since last info call in seconds with unit attached"""
        return f"{self.elapsedInfoTime:.3f} s"

    def info(self, text="Elapsed: STOPTIME"):
        """Prints elapsed time and the text. You can use tokens: TIME, STOPTIME, INFOTIME."""

        methodByToken = {
            "STOPTIME": lambda: self.elapsedStoptimeString,
            "INFOTIME": lambda: self.elapsedInfotimeString,
            "TIME": lambda: self.elapsedTimeString,
        }

        usingToken = False

        for token in methodByToken:
            if token in text:
                replaceBy = methodByToken[token]()
                text = text.replace(token, replaceBy)
                usingToken = True

        if usingToken:
            info(text)
        elif text:
            info(f"{self.elapsedTimeString}: {text}")
        else:
            info(f"{self.elapsedTimeString}")

        self.infoTime = time.time()

    def __str__(self):
        return f"Watch: {self.result}"

    def __repr__(self):
        return self.__str__()


staticWatch = Stopwatch()
