from pygame import Surface


class DrawingIntent:
    """Contains information of text that should be drawn."""

    def __init__(self, size: tuple[int, int], offset, surface: Surface):
        self.size = size
        self.offset = offset
        self.surface = surface
