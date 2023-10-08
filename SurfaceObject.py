import pygame
from typing import Any, List, Optional, Sequence, Tuple, Union, overload

from pygame import Surface
from Helper import *

class SurfaceObject:
    """
    Provides a surface with transparency that can be drawn on.
    All you need to do is draw something on self.surface (self.surface.blit(...)) and call the draw_on_parent method.
    """

    def __init__(self, parent_surface: Surface, surface_width, surface_height):
        self.parent_surface = parent_surface # The surface to draw on
        self.size = (surface_width, surface_height)
        self.width = surface_width
        self.height = surface_height
        self.half_width = surface_width // 2
        self.half_height = surface_height // 2
        self.surface = Surface(
            (surface_width, surface_height), pygame.SRCALPHA, 32).convert_alpha()

    def blit(self, surface, position = (0, 0)):
        """ Transfer a surface on this surface. """
        self.surface.blit(surface, position)

    def clear(self):
        self.surface.fill(Transparent)

    def update():
        pass

    def draw_on_parent(self, position=(0, 0)):
        """ Call in in the draw method. """
        self.parent_surface.blit(self.surface, position)