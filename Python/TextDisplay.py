from Config import Config
from Gui.DrawingIntent import DrawingIntent
from Helper import *
from Gui.SurfaceObject import SurfaceObject
from pygame import *
from pygame.font import Font
from pygame.rect import Rect
from pygame.mask import *
from logging import *
from ColorHelper import *


class TextDisplay(SurfaceObject):
    """Shows a text that can be filled from left to right in Karaoke stlye."""

    def __init__(
        self,
        parent_surface,
        config: Config,
        text,
        color,
        font: Font,
        highlight_font: Font,
    ):
        (self.width, self.height) = font.size(text)
        (highlight_width, highlight_height) = highlight_font.size(text)

        # Use screen size for 1 word because why not: Because its super slow you dumbass
        super().__init__(parent_surface, 2 * highlight_width, 2.5 * highlight_height)

        assert color != None

        self.config = config
        self.rect: Rect = None
        self.text: str = text
        self.font: Font = font
        self.color: tuple = color
        self.highlighted_font: Font = highlight_font

        (self.width, _) = font.size(text)

        self.position: tuple[int, int] = None
        self.highlighted: bool = None
        self.fill_portion: float = None

        # Debug settings
        self.print_debug_output = False
        self.print_debug_output = True

    def get_the_drawing_intent(self, is_highlighted: bool, color=Gray) -> DrawingIntent:
        """Pretends to draw a text at the specified position. Returns the size of the non-highlighted font."""

        (x, y) = (0, 0)
        self.another_offset = (0, 0)

        if is_highlighted:
            # Render the font bold/bigger but does not change the rect (so the text stays aligned)
            surface = self.highlighted_font.render(self.text, True, color)
            (width, height) = self.font.size(self.text)
            big_rect = surface.get_rect()
            self.another_offset = (
                (width - big_rect.width) / 2.0,
                (height - big_rect.height) / 1.6,
            )
            self.scale = (1.2, 1.2)
        else:
            # Render the font normal
            surface = self.font.render(self.text, True, color)

            rect = surface.get_rect()
            (width, height) = (rect.width, rect.height)
            self.scale = (1, 1)

        return DrawingIntent((width, height), (x, y), surface)

    def draw_text(
        self,
        highlighted: bool,
        color: Color,
        unfill_color: Color,
        fill_portion: float = 1,
    ) -> Rect:
        """Draws a text at the specified position with the text as much colorized as fill_portion specifies it.
        Returns the size (of the non-highlighted font)."""

        self.color = color
        assert type(color) != Color

        highlighting_changes = self.highlighted != highlighted
        fill_portion_changes = self.fill_portion != fill_portion
        color_changes = self.color != color

        # Logs progress change and more
        logging_text = ""

        def progress_to_string(progress):
            assert 0 <= progress <= 1
            if progress <= 0:
                return "🌑"
            elif progress >= 1:
                return "🌕"
            elif 0 < progress <= 0.33:
                return "🌘"
            elif 0.33 < progress <= 0.66:
                return "🌗"
            elif 0.66 < progress < 1:
                return "🌖"

        if fill_portion_changes and self.fill_portion != None:
            logging_text += f"{progress_to_string(self.fill_portion)} ➡ {progress_to_string(fill_portion)}"

        # if highlighting_changes and self.highlighted != None:
        #     logging_text += f"{'◉' if highlighted else '⭘'} "

        if color_changes:
            logging_text += f"| 🎨 {self.color} ➡ {color}"

        if logging_text:
            info(f"{self.text}: {logging_text}")

        self.highlighted = highlighted
        self.fill_portion = fill_portion
        self.color = color

        assert type(color) != Color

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

            # Use fill color if text is filled completely (>= 1)
            fill_color = self.color if fill_portion >= 1 else unfill_color
            intent = self.get_the_drawing_intent(highlighted, fill_color)
            self.blit(intent.surface, intent.offset)

            # Assign size
            (self.width, self.height) = intent.size

            if fill_portion > 0 and fill_portion < 1:
                # Draw fill color (fill from left to right in Karaoke style)
                intent = self.get_the_drawing_intent(highlighted, self.color)
                partial_width = fill_portion * intent.surface.get_width()
                override_rect = Rect(0, 0, partial_width, intent.surface.get_height())
                override_surface = intent.surface.subsurface(
                    override_rect
                )  # Get partial surface defined by the rect

                self.blit(override_surface, intent.offset)

            # info("Drawed", self.text, " with color", fill_color, " and fill portion", fill_portion)

        return (self.width, self.height)

    def __str__(self) -> str:
        return "TextDisplay: " + self.text

    def __repr__(self) -> str:
        return self.__str__()
