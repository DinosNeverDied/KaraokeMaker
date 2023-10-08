from SurfaceObject import SurfaceObject
from Waveform import Transparent
import pygame
from pygame.locals import QUIT, KEYDOWN, K_SPACE, K_LEFT, K_RIGHT, K_DOWN, K_UP
from math import floor, ceil
import os
from os import path
from pygame.rect import Rect
from Config import Config
from Helper import *
from Verse import Verse
from pygame.font import Font
import pygame
from pygame import *
from Translation import Translation

def measure_text(text, font) -> Rect:
    surface = font.render(text, True, White)
    return surface.get_rect()

class WhitespaceRequest:
    """ Indicates that whitespace is needed where this occurs. """
    def __init__(self):
        pass

    def __repr__(self) -> str:
        return "Request: _"

class SyllableRequest:
    """ Contains the syllable to render and the translation. """
    def __init__(self, syllable: str, translation: Translation):
        self.syllable = syllable
        self.translation = translation

    def __repr__(self) -> str:
        return "Request: " + str(self.syllable)

class Drawing:
    def __init__(self, rect: Rect, font: Font, position, surface: Surface):
        self. rect = rect
        self. font = font
        self. position = position
        self. surface = surface

class VerseDisplay(SurfaceObject):
    def __init__(self, screen, config: Config, verses):
        super().__init__(screen, config.window_width, config.window_height)

        self.config = config
        self.default_font = pygame.font.Font(self.config.font_path, 50) # Arbitrary starting font size

        self.verses = verses
        self.current_verse = None
        self.verse_index = -1 # -1 means no verse visible
        self.syllable_index = -1 # -1 means no syllable is highlighted

        self.japanese_width = 0
        self.japanese_center = 0
        self.english_width = 0
        self.english_center = 0

        self.highlighted_request_by_index = {}
    
        self.update_drawing_height()

        if config.immediatly_show_lyrics:
            self.advance_verse()
            self.update()

        # Debug options
        # self.verse_index = 10

    def reset(self):
        """ Go to start of verse. """
        self.syllable_index = 0

    def retreat_verse(self):
        """ Retreat to the last line in lyrics.
        Returns false when song is already at start. """

        # Is song already at start?
        if self.verse_index < 0:
            self.current_verse = None
            return False
        
        self.verse_index -= 1

        if self.verse_index < 0:
            self.current_verse = None
            return False
        
        self.current_verse: Verse = self.verses[self.verse_index]
        self.syllable_index = self.current_verse.syllable_count
        self.setup_verse()
        return True
    
    def update_drawing_height(self):
        self.drawing_height = self.config.lyrics_drawing_height_portion * self.height

    def update_config(self, config):
        self.config = config
        self.update_drawing_height()
        self.setup_verse()
        self.update()

    def advance_verse(self):
        """ Advance to the next line in lyrics.
        Returns false when song is already at end. """
        self.verse_index += 1
        # Is song at end?
        if self.verse_index >= len(self.verses):
            return False

        self.current_verse: Verse = self.verses[self.verse_index]
        self.syllable_index = -1

        self.setup_verse()
        return True


    def setup_verse(self):
        """ Sets up all configuration (scaling, spacing) for the current verse. """
        # print("Verse:", self.verse_index)    

        # Measure font size for this verse
        # Space
        default_font_size = self.default_font.get_height()
        total_space_distance_romaji = self.current_verse.japanese_word_count * self.config.space_distance_multiplier * default_font_size
        total_space_distance_english = self.current_verse.english_word_count * self.config.space_distance_english_multiplier * default_font_size
        # Total
        self.romaji_width = measure_text(self.current_verse.romaji, self.default_font).width + total_space_distance_romaji
        self.japanese_width = measure_text(self.current_verse.english, self.default_font).width + total_space_distance_english


        # The scaling is determined based on the max width of english or romaji text
        scale = self.config.lyrics_screen_width * self.config.window_width / max(self.romaji_width, self.japanese_width) # Watashi dake wo... self.romaji_width = 814
        self.font_size = min(self.config.max_unhighlighted_font_size, int(scale * 50))
        self.font = Font(self.config.font_path, self.font_size)
        self.highlight_font = Font(self.config.highlight_font_path,
                                   int(self.config.font_size_highlight_multiplier * self.font_size))
        self.highlight_font_english = Font(self.config.highlight_font_path, self.font_size)

        self.space_distance = self.config.space_distance_multiplier * self.font_size
        self.space_distance_english = self.config.space_distance_english_multiplier * self.font_size

        # Collect syllable requests
        self.requests = []
        for translation in self.current_verse.translations:
            for syllable_list in translation.syllable_lists:
                # Add syllables
                for syllable in syllable_list:
                    self.requests.append(SyllableRequest(syllable, translation))
                # Add whitespace
                self.requests.append(WhitespaceRequest())
        # Syllables requests only        
        self.syllable_requests = [it for it in self.requests if isinstance(it, SyllableRequest)]

        # Measure total japanese width
        self.japanese_word_displays = []
        x = 0
        for request in self.requests:
            if isinstance(request, SyllableRequest):
                drawing = self.measure_text(request.syllable, x, 0, self.font, self.font, White, False)
                x += self.space_distance + drawing.rect.width
                self.japanese_word_displays.append(WordDisplay(self.surface, self.config))
            elif isinstance(request, WhitespaceRequest):
                x += self.space_distance
        self.japanese_width = x

        # Measure total english width
        self.english_word_displays = []
        x = 0
        for word in self.current_verse.english_words:
            drawing = self.measure_text(word, x, 0, self.font, self.font, White, False)
            x += drawing.rect.width + self.space_distance_english

            self.english_word_displays.append(WordDisplay(self.surface, self.config))
        self.english_width = x

        print("Widths: japanese =:", str0(self.japanese_width), "| english =", str0(self.english_width))

    def retreat_syllable(self):
        """ Goes to the last syllable or word. Returns false when song is already at start."""

        if self.syllable_index < 0:
            return self.retreat_verse()
        
        self.syllable_index -= 1

        if self.syllable_index < 0:
            return self.retreat_verse()

        return True
    
    def advance_syllable(self):
        """ Goes to the next syllable or word. Returns false when song is already at end. """
        self.syllable_index += 1

        # current_verse may be None at start
        if not self.current_verse or self.syllable_index >= self.current_verse.syllable_count:
            return self.advance_verse()

        return True
      
    def update(self):
        """ Resets the surface and draws japanese and english lyrics to it. """
        self.surface.fill(Transparent)

        if self.current_verse:
            highlighted_request = self.draw_japanese()
            self.draw_english(highlighted_request)

    def draw_japanese(self) -> Translation:
        """ Creates syllables requests and uses them later to draw the syllables.
        May return request of highlighted translation. """

        x = self.half_width - self.japanese_width / 2
        y = self.drawing_height

        # Draw syllables
        syllable_index = 0
        highlighted_request = None
        for request in self.requests:
            if isinstance(request, SyllableRequest):
                # Check if highlighted
                if syllable_index == self.syllable_index:
                    highlighted_request = self.syllable_requests[syllable_index]

                # Draw text
                # rect = self.draw_text(request.syllable, x, y, self.font, self.highlight_font, request.translation.color, request == highlighted_request)
                word_display : WordDisplay = self.japanese_word_displays[syllable_index]
                word_display.clear()
                rect = word_display.draw_text(request.syllable, x, y, self.font, self.highlight_font, request.translation.color, request == highlighted_request)
                word_display.draw_on_parent()

                syllable_index += 1
                x += self.space_distance + rect.width
            elif isinstance(request, WhitespaceRequest):
                x += self.space_distance

        return highlighted_request.translation if highlighted_request else None

    def draw_english(self, highlighted_translation):

        x = self.half_width - self.english_width / 2
        y = self.drawing_height + self.config.distance_between_lines_multiplier * self.font_size

        # Draw words
        for index, word in enumerate(self.current_verse.english_words):
            color = White

            # Look for fitting translation
            for translation in self.current_verse.translations:
                if translation.english_term_indices != None and index in translation.english_term_indices:
                    color = translation.color
                    break
            else:
                translation = None

            draw_highlighted = highlighted_translation != None and highlighted_translation == translation

            # Dont colorize nor highlight determiners
            if word in ["the", "a"]:
                color = White
                draw_highlighted = False

            # Draw text
            # word_display = WordDisplay(self.surface, self.config)
            word_display : WordDisplay = self.english_word_displays[index]
            word_display.clear()
            rect = word_display.draw_text(word, x, y, self.font, self.highlight_font_english, color, draw_highlighted)
            word_display.draw_on_parent()
            # rect = self.draw_text(word, x, y, self.font, self.highlight_font_english, color, draw_highlighted)

            x += rect.width + self.space_distance_english



    def measure_text(self, text, x, y, font, highlighted_font, color, draw_highlighted: bool) -> Drawing:
        """ Pretends to draw a text at the specified position. Returns the size (of the non-highlighted font). """
        # Always render non-highlighted font to get its size
        surface = font.render(text, True, color)
        rect = surface.get_rect()

        if draw_highlighted:
            # Render the font bold/bigger but does not change the rect (so text stays aligned)
            surface = highlighted_font.render(text, True, color)
            font = highlighted_font
            big_rect = surface.get_rect()
            x += (rect.width - big_rect.width) / 2.0
            y += (rect.height - big_rect.height) / 1.6

        return Drawing(rect, font, (x, y), surface)
    


    def draw_text(self, text, x, y, font, highlighted_font, color, draw_highlighted: bool) -> Rect:
        """ Draws a text at the specified position. Returns the size (of the non-highlighted font). """

        drawing = self.measure_text(text, x, y, font, highlighted_font, color, draw_highlighted)
        (rect, font, (x, y), surface) = (drawing.rect, drawing.font, drawing.position, drawing.surface)
        # # Always render non-highlighted font to get its size
        # surface = font.render(text, True, color)
        # rect = surface.get_rect()

        # if draw_highlighted:
        #     # Render the font bold/bigger but does not change the rect (so text stays aligned)
        #     surface = highlighted_font.render(text, True, color)
        #     font = highlighted_font
        #     big_rect = surface.get_rect()
        #     x += (rect.width - big_rect.width) / 2.0
        #     y += (rect.height - big_rect.height) / 1.6

        # print("Rect: ", rect)

        # Draw outline
        outline_size = 2 # Cannot be bigger than 2, then this hack doesnt work well anymore
        outline_surface = font.render(text, True, Black)
        self.surface.blit(outline_surface, (x + outline_size, y + outline_size))
        self.surface.blit(outline_surface, (x - outline_size, y + outline_size))
        self.surface.blit(outline_surface, (x + outline_size, y - outline_size))
        self.surface.blit(outline_surface, (x - outline_size, y - outline_size))
        self.surface.blit(outline_surface, (x + outline_size, y))
        self.surface.blit(outline_surface, (x - outline_size, y))
        self.surface.blit(outline_surface, (x, y + outline_size))
        self.surface.blit(outline_surface, (x, y - outline_size))

        # Draw fill
        self.surface.blit(surface, (x, y))

        return rect

    # Override existing draw method
    def draw_on_parent(self, position=(0, 0)):
        """ Call in in the draw method. """

        x, y = position
        # Add an offset if the center is not in the center already
        x_offset = 0#self.half_width - (self.japanese_center if self.japanese_width > self.english_width else self.english_center)
        self.parent_surface.blit(self.surface, (x + x_offset, y))

class WordDisplay(SurfaceObject):
    def __init__(self, surface, config: Config):
        super().__init__(surface, config.window_width, config.window_height) # Use screen size for 1 word because why not


    def draw_text(self, text, x, y, font, highlighted_font, color, draw_highlighted: bool) -> Rect:
        """ Draws a text at the specified position. Returns the size (of the non-highlighted font). """

        # (rect, font, (x, y), surface) = self.measure_text(text, x, y, font, highlighted_font, color, draw_highlighted)

        # Always render non-highlighted font to get its size
        surface = font.render(text, True, color)
        rect = surface.get_rect()

        if draw_highlighted:
            # Render the font bold/bigger but does not change the rect (so text stays aligned)
            surface = highlighted_font.render(text, True, color)
            font = highlighted_font
            big_rect = surface.get_rect()
            x += (rect.width - big_rect.width) / 2.0
            y += (rect.height - big_rect.height) / 1.6

        print("Rect: ", rect)

        # Draw outline
        outline_size = 2 # Cannot be bigger than 2, then this hack doesnt work well anymore
        outline_surface = font.render(text, True, Black)
        self.surface.blit(outline_surface, (x + outline_size, y + outline_size))
        self.surface.blit(outline_surface, (x - outline_size, y + outline_size))
        self.surface.blit(outline_surface, (x + outline_size, y - outline_size))
        self.surface.blit(outline_surface, (x - outline_size, y - outline_size))
        self.surface.blit(outline_surface, (x + outline_size, y))
        self.surface.blit(outline_surface, (x - outline_size, y))
        self.surface.blit(outline_surface, (x, y + outline_size))
        self.surface.blit(outline_surface, (x, y - outline_size))

        # Draw fill
        self.surface.blit(surface, (x, y))

        return rect