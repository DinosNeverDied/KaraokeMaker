from SurfaceObject import SurfaceObject
from Waveform import Transparent
import pygame
from pygame.locals import QUIT, KEYDOWN, K_SPACE, K_LEFT, K_RIGHT, K_DOWN, K_UP
from math import floor, ceil
import os
from os import path
from pygame.rect import Rect

import pygame


Current_Directory = os.path.dirname(os.path.abspath(__file__))
Font_Directory = path.join(Current_Directory, "Font")

White = (255, 255, 255)
Black = (22, 22, 22)

FontSize = 40
Highlight_Font_Size = 46
# Outline_Font_Size = 44

Font_Path = path.join(Font_Directory, "NotoSans-Light.ttf")
Bold_Font_Path = path.join(Font_Directory, "NotoSans-Bold.ttf")
Font = pygame.font.Font(Font_Path, FontSize)
Highlight_Font = pygame.font.Font(Bold_Font_Path, Highlight_Font_Size)
Highlight_Font_English = pygame.font.Font(Bold_Font_Path, FontSize)
Outline_Font = pygame.font.Font(Bold_Font_Path, FontSize)

SpaceDistance = 12
SpaceDistanceEnglish = 16


def measure_text(text, font) -> Rect:
    surface = font.render(text, True, White)
    return surface.get_rect()


class WhitespaceInfo:
    def __init__(self):
        pass


class SyllableInfo:
    def __init__(self, syllable, translation):
        self.syllable = syllable
        self.translation = translation


class LyricsDisplay(SurfaceObject):
    def __init__(self, verses, width, height):
        super().__init__(width, height)

        self.verses = verses
        self.verse_index = 0
        self.current_verse = verses[0]
        self.syllable_index = -1 # -1 means no syllable is highlighted

    def reset(self):
        """ Go to start of verse. """
        self.syllable_index = 0

    def advance_verse(self):
        """ When certain key is press, advanced to the next line in lyrics.
        Returns false when song is complete. """
        self.verse_index += 1
        self.syllable_index = -1

        if self.verse_index >= len(self.verses):
            return False

        self.current_verse = self.verses[self.verse_index]

        return True

    def advance_syllable(self):
        """ Goes to the next syllable or word. Returns false when song is complete. """
        self.syllable_index += 1

        if self.syllable_index >= self.current_verse.syllable_count:
            return self.advance_verse()

        return True

    def draw_japanese(self) -> SyllableInfo:
        """ Returns info of highlighted syllable. """
        # Collect syllable information
        highlighted_info: SyllableInfo = None
        index = 0
        infos = []
        for translation in self.current_verse.translations:
            for syllable_list in translation.syllable_lists:
                for syllable in syllable_list:
                    infos.append(SyllableInfo(syllable, translation))
                    if index == self.syllable_index:
                        highlighted_info = infos[-1]
                    index += 1
                infos.append(WhitespaceInfo())

        # Measure text (roundabout)
        rect = measure_text(''.join(self.current_verse.japanese_words), Font)
        # x = 0
        x = self.half_width - (rect.width + len(infos) * SpaceDistance) / 2
        y = self.half_height

        # Iterate infos
        for info in infos:

            if isinstance(info, WhitespaceInfo):
                x += SpaceDistance
            else:
                rect = self.draw_text(info.syllable, x, y, Font, Highlight_Font, info.translation.color, info == highlighted_info)
                x += rect.width + SpaceDistance

        return highlighted_info
    
    def update(self):

        self.surface.fill(Transparent)

        highlighted_info = self.draw_japanese()
        self.draw_english(highlighted_info)

    def draw_english(self, highlighted_info):

        # Measure text (roundabout)
        rect = measure_text(
            ''.join(self.current_verse.english_words), Font)
        x = self.half_width - (rect.width
                                 + self.current_verse.english_word_count * SpaceDistanceEnglish) / 2
        y = self.half_height + 80

        for index, word in enumerate(self.current_verse.english_words):
            color = White
            for translation in self.current_verse.translations:
                if translation.indexes_in_english_sentence != None and index in translation.indexes_in_english_sentence:
                    color = translation.color
                    break
            else:
                translation = None

            rect = self.draw_text(word, x, y, Font, Highlight_Font_English, color, highlighted_info and highlighted_info.translation == translation)

            x += rect.width + SpaceDistanceEnglish
        
    def draw_text(self, text, x, y, font, highlighted_font, color, draw_highlighted: bool) -> Rect:
        """ Draws a text at the specified position. Returns the size (of the non-highlighted font). """
        # Always render non-highlighted font to get its size
        surface = font.render(text, True, color)
        rect = surface.get_rect()

        if draw_highlighted:
            # Override surface but not rect
            surface = highlighted_font.render(text, True, color)
            font = highlighted_font
            big_rect = surface.get_rect()
            x += (rect.width - big_rect.width) / 2.0
            y += (rect.height - big_rect.height) / 1.6

        # Draw outline
        outline_size = 2 # Cannot be bigger than 2, then this hack doesnt work anymore
        outline_surface = font.render(text, True, Black)
        self.surface.blit(outline_surface, (x + outline_size, y + outline_size))
        self.surface.blit(outline_surface, (x - outline_size, y + outline_size))
        self.surface.blit(outline_surface, (x + outline_size, y - outline_size))
        self.surface.blit(outline_surface, (x - outline_size, y - outline_size))
        self.surface.blit(outline_surface, (x + outline_size, y))
        self.surface.blit(outline_surface, (x - outline_size, y))
        self.surface.blit(outline_surface, (x, y + outline_size))
        self.surface.blit(outline_surface, (x, y - outline_size))

        self.surface.blit(surface, (x, y))




        return rect

