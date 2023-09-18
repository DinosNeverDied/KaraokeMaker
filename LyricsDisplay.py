from SurfaceObject import SurfaceObject
from Waveform import Transparent
import matplotlib.pyplot as plt
import pygame
from pygame.locals import QUIT, KEYDOWN, K_SPACE, K_LEFT, K_RIGHT, K_DOWN, K_UP
from math import floor, ceil
from JapaneseTerm import JapaneseTerm
from LyricsWalker import LyricsWalker
import os
from os import path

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
Font_Path = path.join(Current_Directory, "NotoSans-Regular.ttf")
# Big_Font_Path = path.join(Current_Directory, "NotoSans-Regular.ttf")
Font = pygame.font.Font(Font_Path, 40)
BigFont = pygame.font.Font(Font_Path, 48)


class LyricsDisplay(SurfaceObject):
    def __init__(self, verses, width, height):
        super().__init__(width, height)

        self.verses = verses
        self.line_index = -1
        self.walker = LyricsWalker(verses)

    def update(self):

        # print("\nUpdating LyricsDisplay")

        # Measure text (roundabout)
        text_surface = Font.render(
            ' '.join(self.walker.get_all_syllables()), True, White)
        rect = text_surface.get_rect()

        original_x = Half_Window_Width - rect.width // 2
        y_japanese = Half_Window_Height

        self.surface.fill(Transparent)

        highlighted_term = None

        x = original_x
        y_english = y_japanese + 80

        # Get highlighted term
        for word_index, term in enumerate(self.walker.current_verse.terms):
            for syllable_index, syllable in enumerate(term.syllables):
                if self.walker.word_index == word_index and self.walker.syllable_index == syllable_index:
                    highlighted_term = term
                    print("Highlighted: " + highlighted_term.romaji)

        # Draw japanese lyrics
        for word_index, term in enumerate(self.walker.current_verse.terms):
            for syllable_index, syllable in enumerate(term.syllables):
                text_surface = Font.render(
                    syllable, True, term.translation.color)
                rect = text_surface.get_rect()
                (pos_x, pos_y) = (x, y_japanese)
                if self.walker.word_index == word_index and self.walker.syllable_index == syllable_index:
                    # Draw current word bigger
                    text_surface = BigFont.render(
                        syllable, True, term.translation.color)
                    big_rect = text_surface.get_rect()
                    pos_x += (rect.width - big_rect.width) / 2.0
                    pos_y += (rect.height - big_rect.height) / 2.0
                self.surface.blit(text_surface, (pos_x, pos_y))
                x += rect.width + 9
            x += 18

        x = original_x

        # Draw english lyrics
        for english_word in self.walker.current_verse.english_words:

            # Find japanese term for the english word
            term: JapaneseTerm = None
            for translation in self.walker.current_verse.translations:
                if translation.english == english_word:
                    # Corresponding translation in verse was found. Now find the japanese term in the sentence to get its color
                    print(english_word + " -> " + translation.term.romaji)
                    term = translation.term
                    break

            if term == None:
                if english_word.lower() not in ["a", "an", "the"]:
                    print("No term found for " + english_word + " :(((((")

            text_surface = Font.render(
                english_word, True, term.translation.color if term != None else White)
            rect = text_surface.get_rect()
            (pos_x, pos_y) = (x, y_english)
            if term != None and term == highlighted_term:
                # Draw one word bigger
                text_surface = BigFont.render(
                    english_word, True, term.translation.color)
                big_rect = text_surface.get_rect()
                pos_x += (rect.width - big_rect.width) / 2.0
                pos_y += (rect.height - big_rect.height) / 2.0
            self.surface.blit(text_surface, (pos_x, pos_y))
            x += rect.width + 18
