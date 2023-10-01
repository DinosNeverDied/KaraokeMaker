import pygame


class Button:
    def __init__(self, text, position, size, color, text_color, font, on_click=None):
        self.text = text
        x, y = position
        width, height = size
        self.rect = pygame.Rect(x, y, width, height)
        self.color = color
        self.text_color = text_color
        self.font = font
        self.on_click = on_click

    def draw(self, screen):
        pygame.draw.rect(screen, self.color, self.rect)
        text_surface = self.font.render(self.text, True, self.text_color)
        text_rect = text_surface.get_rect(center=self.rect.center)
        screen.blit(text_surface, text_rect)

    def check_click(self, position):
        if self.rect.collidepoint(position):
            self.on_click()