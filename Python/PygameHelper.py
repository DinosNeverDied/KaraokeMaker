import pygame
import ctypes
from pygame.rect import Rect
from pygame.font import Font
from pygame import *
from Helper import *


def measure_text(text: str, font: Font) -> Rect:
    surface = font.render(text, True, Transparent)
    return surface.get_rect()


def sum(position, other_position):
    return (position[0] + other_position[0], position[1] + other_position[1])


def bring_pygame_window_to_foreground():
    handle = pygame.display.get_wm_info()["window"]
    ctypes.windll.user32.ShowWindow(handle, 9)  # SW_RESTORE
    ctypes.windll.user32.SetForegroundWindow(handle)
