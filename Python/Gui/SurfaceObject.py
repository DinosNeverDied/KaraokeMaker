import pygame
from pygame import Surface
from PygameHelper import *
from Helper import *
from logging import *


class SurfaceObject:
    """
    Provides a surface with transparency that can be drawn on.
    All you need to do is draw something on self.surface (self.surface.blit(...)) and call the draw_on_parent method.

    Also supports blending in and out, efficient drawing using self.request_redraw and much more.
    """

    def __init__(
        self,
        parent_surface: Surface,
        surface_width: float,
        surface_height: float,
        name: str = None,
    ):
        self.parent_surface = parent_surface  # The surface to draw on
        self.size = (surface_width, surface_height)
        self.scale = (1, 1)
        self.width = surface_width
        self.height = surface_height
        self.name = name if name else str(type(self))
        self.halfWidth = surface_width // 2
        self.half_height = surface_height // 2
        self.visible = True
        self.surface = Surface(
            (surface_width, surface_height), pygame.SRCALPHA, 32
        ).convert_alpha()

        self.was_draw_requested = False
        """ Is set to true by self.request_redraw. This will trigger self.draw in self.redraw_if_needed. """

        self.blending = False
        """ Is the surface object currently blending in or out? """

        self.offset = (0, 0)
        self.another_offset = (0, 0)

    def set_visible(self, visible):
        """Returns true when visible states changed."""
        if self.visible != visible:
            self.visible = visible
            self.requestDraw()

    @property
    def alpha(self):
        return self.surface.get_alpha()

    @alpha.setter
    def alpha(self, value):
        self.surface.set_alpha(value)

    def startBlending(
        self,
        start_alpha,
        target_alpha,
        blending_seconds,
        action_on_finished=None,
        currentTime=None,
    ):
        """Moves the alpha value from start to target in the given time.
        Can use target values outside of 0..255 in order to stay at 100 % before fading out.
        """
        self.blending = True
        self.start_alpha = start_alpha
        self.target_alpha = target_alpha
        self.blending_start_time = currentTime
        self.blending_duration = blending_seconds
        self.action_on_finished_blending = action_on_finished

        if target_alpha != 0:
            self.visible = True

    def update(self, currentTime=None):
        """Do logic here."""
        if self.blending:
            current_blending_duration = currentTime - self.blending_start_time
            blending_progress = min(
                1, current_blending_duration / self.blending_duration
            )

            # self.info("alpha:" + str(self.alpha))
            new_alpha = clamp(
                int(
                    self.start_alpha
                    + (self.target_alpha - self.start_alpha) * blending_progress
                ),
                0,
                255,
            )
            if self.alpha != new_alpha:
                self.alpha = new_alpha
                self.was_draw_requested = True

            if blending_progress == 1:
                self.blending = False
                if self.alpha == 0:
                    self.visible = False
                if self.action_on_finished_blending:
                    self.action_on_finished_blending()

    def requestDraw(self):
        """Sets self.was_draw_requested to true and causes draw() to be called in the next frame."""
        self.was_draw_requested = True

    def drawIfRequested(self):
        """Draws the surface objects if self.need_to_redraw is true.
        Extend this to surfaces on self.surface?"""
        if self.was_draw_requested:
            self.was_draw_requested = False
            self.draw()

    def draw(self):
        """Forces a draw of the surface object.
        Extend this to surfaces on self.surface?"""
        pass

    def drawOnParent(self, position=(0, 0)):
        """Call this to draw self.surface on the parent."""
        if self.visible and self.alpha > 0:
            self.parent_surface.blit(
                self.surface, sum(position, sum(self.offset, self.another_offset))
            )

    def blit(self, surface: Surface, position=(0, 0)):
        """Transfer a surface on this surface."""
        size = surface.get_size()

        # Scale the surface
        if self.scale != (1, 1):
            newSize = (size[0] * self.scale[0], size[1] * self.scale[0])
            # TopLeft is the default anchor.
            surface = pygame.transform.scale(surface, newSize)
            position = (position[0] - 0.1 * newSize[0], position[1] - 0.1 * newSize[1])

        self.surface.blit(surface, position)

    def clear(self):
        self.surface.fill(Transparent)

    def info(self, message):
        info(self.name + " " + str(message))
