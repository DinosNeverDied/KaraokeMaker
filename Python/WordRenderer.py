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

infoLoggingEnabled = False


class WordRenderer(SurfaceObject):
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
        self.filledColor: tuple = color
        self.highlighted_font: Font = highlight_font

        (self.width, _) = font.size(text)

        self.position: tuple[int, int] = None
        self.highlighted: bool = None
        self.fillPortion: float = None

        # Debug settings
        self.print_debug_output = False
        self.print_debug_output = True

    def createDrawingIntent(self, is_highlighted: bool, color=Gray) -> DrawingIntent:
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
        else:
            # Render the font normal
            surface = self.font.render(self.text, True, color)

            rect = surface.get_rect()
            (width, height) = (rect.width, rect.height)
            self.scale = (1, 1)

        return DrawingIntent((width, height), (x, y), surface)

    def drawText(
        self,
        highlighted: bool,
        filled_color: Color,
        unfilled_color: Color,
        fillPortion: float = 1,
    ) -> Rect:
        """Draws a text at the specified position with the text as much colorized as fillPortion specifies it.
        Returns the size (of the non-highlighted font)."""

        self.filledColor = filled_color
        self.unfilled_color = unfilled_color

        assert type(filled_color) != Color

        highlighting_changes = self.highlighted != highlighted
        fillPortion_changes = self.fillPortion != fillPortion
        color_changes = self.filledColor != filled_color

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

        if fillPortion_changes and self.fillPortion != None:
            logging_text += f"{progress_to_string(self.fillPortion)} ➡ {progress_to_string(fillPortion)}"

        # if highlighting_changes and self.highlighted != None:
        #     logging_text += f"{'◉' if highlighted else '⭘'} "

        if color_changes:
            logging_text += f"| 🎨 {self.filledColor} ➡ {filled_color}"

        if logging_text:
            self.info(f"{self.text}: {logging_text}")

        self.highlighted = highlighted
        self.fillPortion = fillPortion
        self.filledColor = filled_color

        assert type(filled_color) != Color

        # Redraw only if parameter changes
        if highlighting_changes or fillPortion_changes or color_changes:
            self.clear()

            # Draw outline
            intent = self.createDrawingIntent(highlighted, Black)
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

            isFilledCompletely = fillPortion >= 1

            # Draw first text
            # Use fill color if text is filled completely (>= 1)
            color = filled_color if isFilledCompletely else unfilled_color
            intent = self.createDrawingIntent(highlighted, color)
            self.blit(intent.surface, intent.offset)

            # Assign size by using the main intent (which is not cut off)
            (self.width, self.height) = intent.size

            if not isFilledCompletely:
                # Draw second text which. This text be cut off as defined by fillPortion.
                # Draw fill color (fill from left to right in Karaoke style)
                intent = self.createDrawingIntent(highlighted, filled_color)
                partial_width = fillPortion * intent.surface.get_width()
                override_rect = Rect(0, 0, partial_width, intent.surface.get_height())
                # Get partial surface defined by the rect
                override_surface = intent.surface.subsurface(override_rect)

                self.blit(override_surface, intent.offset)

            self.info(
                f"Drawed: {self.text} | fill = {str2(fillPortion)} {filled_color}"
            )

            if 0.9612 < fillPortion < 0.9614:
                pass
            if self.text == "—" and filled_color == (220, 140, 20):
                pass

        return (self.width, self.height)

    def __str__(self) -> str:
        return "TextDisplay: " + self.text

    def __repr__(self) -> str:
        return self.__str__()

    def info(self, text):
        if infoLoggingEnabled:
            info(text)
