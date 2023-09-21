from SurfaceObject import SurfaceObject
from Waveform import Transparent
import pygame
from pygame.locals import QUIT, KEYDOWN, K_SPACE, K_LEFT, K_RIGHT, K_DOWN, K_UP
from math import floor, ceil
from JapaneseTerm import JapaneseTerm
import os
from os import path
from pygame.rect import Rect

import pygame
Current_Directory = os.path.dirname(os.path.abspath(__file__))

Window_Height = 600
Window_Width = 1200
Half_Window_Height = Window_Height // 2  # Floor division
Half_Window_Width = Window_Width // 2  # Floor division
Quarter_Window_Height = Window_Height // 4
Window_Size = (Window_Width, Window_Height)
Sampling_Rate = 1000.0
Transparent = (0, 0, 0, 0)
White = (255, 255, 255)
Blue = (0, 0, 255)
Green = (0, 255, 0)
Black = (0, 0, 0)
Font_Path = path.join(Current_Directory, "NotoSans-Light.ttf")
Big_Font_Path = path.join(Current_Directory, "NotoSans-Bold.ttf")
Font = pygame.font.Font(Font_Path, 40)
BigFont = pygame.font.Font(Big_Font_Path, 46)
BigFontEnglish = pygame.font.Font(Big_Font_Path, 40)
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
        self.syllable_index = 0

    def reset(self):
        """ Go to start of verse. """
        self.syllable_index = 0

    def advance_verse(self):
        """ When certain key is press, advanced to the next line in lyrics.
        Returns false when song is complete. """
        self.verse_index += 1
        self.syllable_index = 0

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

    def update(self):

        self.surface.fill(Transparent)

        # Draw japanese syllables

        # Collect syllable information
        highlighted_info = None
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
        x = Half_Window_Width - (rect.width + len(infos) * SpaceDistance) / 2
        y = Half_Window_Height

        # Iterate infos
        for info in infos:

            if isinstance(info, WhitespaceInfo):
                x += SpaceDistance
                continue

            text_surface = Font.render(
                info.syllable, True, info.translation.color)
            rect = text_surface.get_rect()
            (pos_x, pos_y) = (x, y)
            if info == highlighted_info:
                # Draw current syllable bigger
                text_surface = BigFont.render(
                    info.syllable, True, info.translation.color)
                big_rect = text_surface.get_rect()
                pos_x += (rect.width - big_rect.width) / 2.0
                pos_y += (rect.height - big_rect.height) / 1.6
            self.surface.blit(text_surface, (pos_x, pos_y))
            x += rect.width + SpaceDistance

        # Draw english words

        # Measure text (roundabout)
        rect = measure_text(
            ''.join(self.current_verse.english_words), Font)
        x = Half_Window_Width - (rect.width
                                 + self.current_verse.english_word_count * SpaceDistanceEnglish) / 2
        y = Half_Window_Height + 80

        for index, word in enumerate(self.current_verse.english_words):
            color = White
            for translation in self.current_verse.translations:
                if translation.indexes_in_english_sentence != None and index in translation.indexes_in_english_sentence:
                    color = translation.color
                    break
            else:
                translation = None
            text_surface = Font.render(word, True, color)
            rect = text_surface.get_rect()
            (pos_x, pos_y) = (x, y)
            if translation == highlighted_info.translation:
                # Draw current word bigger
                text_surface = BigFontEnglish.render(
                    word, True, color)
                big_rect = text_surface.get_rect()
                pos_x += (rect.width - big_rect.width) / 2.0
                pos_y += (rect.height - big_rect.height) / 1.6
            self.surface.blit(text_surface, (pos_x, pos_y))
            x += rect.width + SpaceDistanceEnglish
