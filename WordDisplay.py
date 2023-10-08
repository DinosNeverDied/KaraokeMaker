from Config import Config
from Helper import *
from SurfaceObject import SurfaceObject
import pygame
from pygame import *
from pygame.font import Font
from pygame.rect import Rect
from pygame.mask import *

class DrawingIntent:
    def __init__(self, rect: Rect, font: Font, position, surface: Surface):
        self.rect = rect
        self.font = font
        self.position = position
        self.surface = surface

class WordDisplay(SurfaceObject):
    """ Shows a text. """

    def __init__(self, parent_surface, config: Config, text, font, highlighted_font):
        super().__init__(parent_surface, config.window_width, config.window_height) # Use screen size for 1 word because why not

        self.config = config
        self.intent: DrawingIntent = None
        self.text: str = text
        self.font: Font = font
        self.highlighted_font: Font = highlighted_font

        self.position: tuple[int, int] = None
        self.color: Color = None
        self.highlighted: bool = None

        # Debug settings
        self.print_debug_output = False

    def measure_text(self, position, color, highlighted: bool) -> DrawingIntent:
        """ Pretends to draw a text at the specified position. Returns the size (of the non-highlighted font). """

        (x, y) = position
        font = self.font

        # Always render non-highlighted font to get its size
        surface = font.render(self.text, True, color)
        rect = surface.get_rect()

        if highlighted:
            # Render the font bold/bigger but does not change the rect (so text stays aligned)
            surface = self.highlighted_font.render(self.text, True, color)
            font = self.highlighted_font
            big_rect = surface.get_rect()
            x += (rect.width - big_rect.width) / 2.0
            y += (rect.height - big_rect.height) / 1.6

        return DrawingIntent(rect, font, (x, y), surface)


    def draw_text(self, position, color, highlighted: bool) -> Rect:
        """ Draws a text at the specified position. Returns the size (of the non-highlighted font). """

        color_changes = self.color != color
        highlighting_changes = self.highlighted != highlighted

        if color_changes:
            if self.print_debug_output:
                print(self.text, "| Color", self.color, "=>", color)
            self.color = color
        if highlighting_changes:
            if self.print_debug_output:
                print(self.text, "| Highlighting" if highlighted else "| Unhighlighting")
            self.highlighted = highlighted

        if color_changes or highlighting_changes:
            # Redraw if parameter changes
            self.clear()

            self.intent = self.measure_text(position, color, highlighted)
            (x, y) = self.intent.position

            # # Draw outline
            # outline_size = 2 # Cannot be bigger than 2, then this hack doesnt work well anymore
            # outline_surface = self.drawing.font.render(self.text, True, Black)
            # self.surface.blit(outline_surface, (x + outline_size, y + outline_size))
            # self.surface.blit(outline_surface, (x - outline_size, y + outline_size))
            # self.surface.blit(outline_surface, (x + outline_size, y - outline_size))
            # self.surface.blit(outline_surface, (x - outline_size, y - outline_size))
            # self.surface.blit(outline_surface, (x + outline_size, y))
            # self.surface.blit(outline_surface, (x - outline_size, y))
            # self.surface.blit(outline_surface, (x, y + outline_size))
            # self.surface.blit(outline_surface, (x, y - outline_size))

            # Draw fill
            # self.blit(self.intent.surface, (x, y))
            portion_colorized = 0.3
            (width, height) = (self.intent.surface.get_width(), self.intent.surface.get_height())
            partial_width = portion_colorized * width
            right_rect = Rect(partial_width, 0, width - partial_width, height)
            right_surface: Surface = self.intent.surface.subsurface(right_rect)

            pygame.transform.threshold(right_surface, right_surface,
                                       search_color=self.color, threshold=(222, 222, 222), set_color=White)
            self.blit(right_surface, (x + partial_width, y))    


            # self.blit(right_surface, (x + partial_width, y))    

            # left_rect = Rect(0, 0, partial_width, height)

            # left_surface = self.intent.surface.subsurface(left_rect)

            # Blit the left part surface at (x, y)
            # self.blit(left_surface, (x, y))    

        return self.intent.rect