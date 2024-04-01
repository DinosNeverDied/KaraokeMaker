import time
from logging import *


class Stopwatch:
    """Create a watch to start a measure. Get elapsed seconds with "elapsed" or print them with "info()"."""

    def __init__(self):
        self.restart()

    def restart(self):
        """Sets start time to current time and resets end time."""
        self.start_time = time.time()
        self.end_time = None

    def stop(self):
        """Sets end time for use in elapsed_since_stop()."""
        if not self.end_time:
            self.end_time = time.time()

    @property
    def elapsed(self):
        """Gets elapsed time in seconds."""
        return time.time() - self.start_time

    @property
    def elapsed_till_stop(self):
        return self.end_time - self.start_time

    @property
    def elapsed_string(self):
        """Gets elapsed time in seconds."""
        return f"{self.elapsed:.3f} s"

    @property
    def elapsed_till_stop_string(self):
        """Gets elapsed time in seconds."""
        return f"{self.elapsed_till_stop:.3f} s"

    # @property
    # def result(self):
    #     """Stops the watch and returns a result string."""
    #     self.stop()
    #     return f"{(1000 * self.elapsed_till_stop):.3f} ms"

    def info(self, text=""):
        """Prints elapsed time and the text. Use ELAPSED as placeholder for elapsed time including unit."""
        if "ELAPSED" in text:
            text = text.replace("ELAPSED", self.elapsed_string)
            info(text)
        else:
            info(f"{self.elapsed_string}: {text}")

    def __str__(self):
        return f"Watch: {self.result}"

    def __repr__(self):
        return self.__str__()
