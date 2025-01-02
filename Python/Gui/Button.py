import pygame
from pygame import Rect
from Helper import *
from pygame.font import Font


def reduce_rect(rect: Rect, reduction_per_side: int) -> Rect:
    doubled = 2 * reduction_per_side
    return Rect(
        rect.left + reduction_per_side,
        rect.top + reduction_per_side,
        rect.width - doubled,
        rect.height - doubled,
    )


class Button:
    def __init__(
        self,
        text: str,
        font: Font,
        on_click,
        text_color=Dark,
        position=(0, 0),
        size=(100, 100),
        color=Light,
        border_width=2,
        border_color=Dark,
    ):
        self.text = text
        x, y = position
        width, height = size
        self.rect = Rect(x, y, width, height)
        self.inner_rect = reduce_rect(self.rect, border_width)
        self.color = color
        self.text_color = text_color
        self.font = font
        self.border_color = border_color
        self.on_click = on_click

        self.visible = True

    def draw(self, screen):
        if not self.visible:
            return

        pygame.draw.rect(screen, self.border_color, self.rect)
        pygame.draw.rect(screen, self.color, self.inner_rect)
        text_surface = self.font.render(self.text, True, self.text_color)
        text_rect = text_surface.get_rect(center=self.rect.center)
        screen.blit(text_surface, text_rect)

    def checkClick(self, position):
        """Invokes on_click if the position collides with this button and returns true."""
        if not self.visible:
            return

        collides = self.checkCollission(position)
        if collides:
            self.on_click()
        return collides

    def checkCollission(self, position):
        """Invokes on_click if the position collides with this button and returns true."""
        return self.rect.collidepoint(position)

    def __repr__(self) -> str:
        return "Button:" + str(self.text)
