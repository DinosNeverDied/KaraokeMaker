from Config import Config
from Helper import *
from SurfaceObject import SurfaceObject
import pygame
from pygame import *
from pygame.font import Font
from pygame.rect import Rect
from pygame.mask import *

class DrawingIntent:
    """ Contains information of text that should be drawn. """
    def __init__(self, rect: Rect, font: Font, position, surface: Surface):
        self.rect = rect
        self.font = font
        self.position = position
        self.surface = surface

class WordDisplay(SurfaceObject):
    """ Shows a text. """

    def __init__(self, parent_surface, config: Config, text, color, font, highlighted_font):
        super().__init__(parent_surface, config.window_width, config.window_height) # Use screen size for 1 word because why not

        assert(color != None)

        self.config = config
        self.rect: Rect = None
        self.text: str = text
        self.font: Font = font
        self.color = color
        self.highlighted_font: Font = highlighted_font

        self.position: tuple[int, int] = None
        self.highlighted: bool = None
        self.fill_portion: float = 0

        # Debug settings
        self.print_debug_output = False

    def get_drawing_intent(self, position, highlighted: bool, color = White) -> DrawingIntent:
        """ Pretends to draw a text at the specified position. Returns the size (of the non-highlighted font). """

        (x, y) = position
        font = self.font

        # Always render non-highlighted font to get its size
        surface = font.render(self.text, True, color)
        rect = surface.get_rect()

        if highlighted:
            # Render the font bold/bigger but does not change the rect (so the text stays aligned)
            surface = self.highlighted_font.render(self.text, True, color)
            font = self.highlighted_font
            big_rect = surface.get_rect()
            x += (rect.width - big_rect.width) / 2.0
            y += (rect.height - big_rect.height) / 1.6

        return DrawingIntent(rect, font, (x, y), surface)


    def draw_text(self, position, highlighted: bool, fill_portion: float = 0.5) -> Rect:
        """ Draws a text at the specified position with the text as much colorized as fill_portion specifies it.
        Returns the size (of the non-highlighted font). """

        highlighting_changes = self.highlighted != highlighted
        fill_portion_changes = self.fill_portion != fill_portion

        if highlighting_changes:
            if self.print_debug_output:
                print(self.text, "| Highlighting" if highlighted else "| Unhighlighting")
            self.highlighted = highlighted
        if fill_portion_changes:
            if self.print_debug_output:
                print(self.text, "| Portion", str2(self.fill_portion), "=>", str(fill_portion))
            self.fill_portion = fill_portion

        if highlighting_changes or fill_portion_changes:
            # Redraw if parameter changes
            self.clear()

            intent = self.get_drawing_intent(position, highlighted, self.color if fill_portion >= 1 else White)
            self.blit(intent.surface, intent.position)

            # Assign rect and blit 
            self.rect = intent.rect

            if fill_portion > 0 and fill_portion < 1:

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

                # Draw color
                partial_width = fill_portion * intent.surface.get_width()
                colorized_intent = self.get_drawing_intent(position, highlighted, self.color)
                override_rect = Rect(0, 0, partial_width, intent.surface.get_height())
                override_surface = colorized_intent.surface.subsurface(override_rect)
                self.blit(override_surface, intent.position)    


        return self.rect