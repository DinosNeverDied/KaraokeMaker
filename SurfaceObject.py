# BigFont.set_bold(True)


import pygame


class SurfaceObject:
    """
    Provides a surface with transparency that can be drawn on.
    All you need to do is draw something on self.surface and call the draw method.
    """

    def __init__(self, surface_width, surface_height):

        self.size = (surface_width, surface_height)
        self.width = surface_width
        self.height = surface_height
        self.half_width = surface_width // 2
        self.half_height = surface_height // 2
        self.surface = pygame.Surface(
            (surface_width, surface_height), pygame.SRCALPHA, 32).convert_alpha()

    def draw(self, screen, position=(0, 0)):
        screen.blit(self.surface, position)
