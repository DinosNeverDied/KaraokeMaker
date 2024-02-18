from Config import Config
from Helper import *
from SurfaceObject import SurfaceObject
from pygame import *
from pygame.font import Font
from pygame.rect import Rect
from pygame.mask import *

class DrawingIntent:
    """ Contains information of text that should be drawn. """
    def __init__(self, size: tuple[int, int], offset, surface: Surface):
        self.size = size
        self.offset = offset
        self.surface = surface

class TextDisplay(SurfaceObject):
    """ Shows a text that can be filled from left to right in Karaoke stlye. """

    def __init__(self, parent_surface, config: Config, text, color, font: Font, highlight_font: Font):

        (self.width, self.height) = font.size(text)
        (highlight_width, highlight_height) = highlight_font.size(text)

        super().__init__(parent_surface, 2 * highlight_width, 2.5 * highlight_height) # Use screen size for 1 word because why not: Because its super slow you dumbass

        assert(color != None)

        self.config = config
        self.rect: Rect = None
        self.text: str = text
        self.font: Font = font
        self.color = color
        self.highlighted_font: Font = highlight_font

        (self.width, _) = font.size(text)

        self.position: tuple[int, int] = None
        self.highlighted: bool = None
        self.fill_portion: float = 0

        # Debug settings
        self.print_debug_output = False
        self.print_debug_output = True


    def get_the_drawing_intent(self, is_highlighted: bool, color = White) -> DrawingIntent:
        """ Pretends to draw a text at the specified position. Returns the size of the non-highlighted font. """

        (x, y) = (0, 0)
        self.another_offset = (0, 0)

        if is_highlighted:
            # Render the font bold/bigger but does not change the rect (so the text stays aligned)
            surface = self.highlighted_font.render(self.text, True, color)
            (width, height) = self.font.size(self.text)
            big_rect = surface.get_rect()
            self.another_offset = ((width - big_rect.width) / 2.0, (height - big_rect.height) / 1.6)
        else:
            # Render the fold normal
            surface = self.font.render(self.text, True, color)

            rect = surface.get_rect()
            (width, height) = (rect.width, rect.height)


        return DrawingIntent((width, height), (x, y), surface)


    def draw_text(self, highlighted: bool, color: Color, fill_portion: float = 1) -> Rect:
        """ Draws a text at the specified position with the text as much colorized as fill_portion specifies it.
        Returns the size (of the non-highlighted font). """

        self.color = color

        highlighting_changes = self.highlighted != highlighted
        fill_portion_changes = self.fill_portion != fill_portion
        color_changes = self.color != color

        if highlighting_changes:
            if self.print_debug_output:
                print(self.text, "| Highlighting" if highlighted else "| Unhighlighting")
            self.highlighted = highlighted

        if fill_portion_changes:
            if self.print_debug_output:
                print(self.text, "| Portion", str2(self.fill_portion), "=>", str2(fill_portion))
            self.fill_portion = fill_portion

        if color_changes:
            if self.print_debug_output:
                print(self.text, "| Color", str(self.color), "=>", str(color))
            self.color = color

        # Redraw only if parameter changes
        if highlighting_changes or fill_portion_changes or color_changes:

            self.clear()

            # Draw outline
            intent = self.get_the_drawing_intent(highlighted, Black)
            (x, y) = intent.offset
            outline = 2
            self.blit(intent.surface, (x + outline, y))
            self.blit(intent.surface, (x - outline, y))
            self.blit(intent.surface, (x, y + outline))
            self.blit(intent.surface, (x, y - outline))
            self.blit(intent.surface, (x + outline, y + outline))
            self.blit(intent.surface, (x - outline, y - outline))
            self.blit(intent.surface, (x + outline, y - outline))
            self.blit(intent.surface, (x - outline, y + outline))

            # If text is filled completely (>= 1), then use color, else use white
            fill_color = self.color if fill_portion >= 1 else White
            intent = self.get_the_drawing_intent(highlighted, fill_color)
            self.blit(intent.surface, intent.offset)

            # Assign size
            (self.width, self.height) = intent.size

            if fill_portion > 0 and fill_portion < 1:
                # Draw fill color (fill from left to right in Karaoke style)
                intent = self.get_the_drawing_intent(highlighted, self.color)
                partial_width = fill_portion * intent.surface.get_width()
                override_rect = Rect(0, 0, partial_width, intent.surface.get_height())
                override_surface = intent.surface.subsurface(override_rect) # Get partial surface defined by the rect
                
                self.blit(override_surface, intent.offset)    
                
            # print("Drawed", self.text, " with color", fill_color, " and fill portion", fill_portion)

        return (self.width, self.height)
    
    
    def __str__(self) -> str:
        return "TextDisplay: " + self.text
    
    
    def __repr__(self) -> str:
        return self.__str__()