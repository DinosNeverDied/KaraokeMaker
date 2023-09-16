import librosa.display
import matplotlib.pyplot as plt
import pygame
from pygame.locals import QUIT, KEYDOWN, K_SPACE, K_LEFT, K_RIGHT, K_DOWN, K_UP
import cv2
import numpy as np
from datetime import datetime
from math import floor, ceil
from JapaneseWord import JapaneseWord
from JapaneseWordsWalker import JapaneseWordsWalker

from Waveform import Waveform

Audio_Path = r"D:\Coding\KaraokeMaker\The Cruel Angel's Thesis.mp3"
Video_Path = r"D:\Coding\KaraokeMaker\Output.mp4"
Window_Height = 600
Window_Width = 1200
Half_Window_Height = Window_Height // 2 # Floor division
Half_Window_Width = Window_Width // 2 # Floor division
Quarter_Window_Height = Window_Height // 4
Window_Size = (Window_Width, Window_Height)
Sampling_Rate = 1000.0
Transparent = (0, 0, 0, 0)
White = (255, 255, 255)
Blue = (0, 0, 255)
Green = (0, 255, 0)
Black = (0, 0, 0)
Font_Path = r"D:\Coding\KaraokeMaker\NotoSans-Regular.ttf"
# Big_Font_Path = r"D:\Coding\KaraokeMaker\anime-ace.bold.ttf"
Font = pygame.font.Font(Font_Path, 40)
BigFont = pygame.font.Font(Font_Path, 52)
# BigFont.set_bold(True)

Sound_Enabled = False
Sound_Enabled = True
Video_Enabled = False

class KaraokerMakerGui:

    def __init__(self, lyrics):

        self.lines = [line for line in lyrics.splitlines() if line != ""]
        self.line_index = -1
        self.syllable_index = 0
        
        self.show_next_line()
        self.show_lyrics = True

        self.running = True
        
        pygame.init()
        pygame.display.set_caption('Karaoke Maker')
        self.screen = pygame.display.set_mode(Window_Size)  # Set the window dimensions
        self.clock = pygame.time.Clock()

        # Initialize video playback
        if Video_Enabled:
            self.video_capture = cv2.VideoCapture(Video_Path)
            self.video_frame_rate = 30  # Adjust to match your video's frame rate
            self.current_time = 0

        # Initialize audio playback
        pygame.mixer.init()
        pygame.mixer.music.load(Audio_Path)
        pygame.mixer.music.set_volume(0.5 if Sound_Enabled else 0.0)
        pygame.mixer.music.play()

        self.last_frame_index = -1  # Initialize to an invalid index

        self.waveform = Waveform(Audio_Path, Window_Width, Quarter_Window_Height)

        while self.running:
            self.handle_events()
            self.update()
            self.draw()
            pygame.display.update()
            self.clock.tick(30)  # Adjust the fps for playback speed

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == QUIT:
                self.running = False
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:
                    self.highlight_next_syllable()
                if event.button == 4:
                    # Mouse scroll up
                    self.show_next_line()
                elif event.button == 5:
                    # Mouse scroll down
                    self.toggle_lyrics_visibility()
            elif event.type == KEYDOWN:
                if event.key == K_LEFT:
                    # Reset
                    self.walker.reset()
                if event.key == K_RIGHT:
                    self.highlight_next_syllable()
                if event.key == K_DOWN:
                    self.toggle_lyrics_visibility()
                if event.key == K_UP:
                    # Go to next line immediatly
                    self.show_lyrics = True
                    self.show_next_line()

    def highlight_next_syllable(self):
        # Go one step forward
        self.show_lyrics = True
        if self.walker.increment() == False:
            self.show_next_line()

    # Disable lyrics visually
    def toggle_lyrics_visibility(self):
        self.show_lyrics = not self.show_lyrics

    def show_next_line(self):
        """ When certain key is press, advanced to the next line in lyrics. """
        self.line_index += 1
        self.line = self.lines[self.line_index]
        self.words = self.line.split(' ')
        self.japanese_words = []
        for word in self.words:
            self.japanese_words.append(JapaneseWord(word))
        self.walker = JapaneseWordsWalker(self.japanese_words)


    def update(self):
        self.current_time = pygame.mixer.music.get_pos() / 1000  # in seconds


    def draw(self):
    
        # Reset the screen to black
        self.screen.fill(Black)

        surface = Font.render(' '.join(self.walker.get_all_syllables()), True, White)
        rect = surface.get_rect()
        
        if self.show_lyrics:
            self.draw_lyrics(Half_Window_Width - rect.width // 2, Half_Window_Height)

        # Draw the waveform
        self.waveform.draw(self.screen, max(0, self.current_time), 5)

        if Video_Enabled:
            self.draw_video_frame()

    def draw_lyrics(self, x, y):
        for word_index, word in enumerate(self.japanese_words):
            for syllable_index, syllable in enumerate(word.syllables):
                surface = Font.render(syllable, True, word.color)
                rect = surface.get_rect()
                (pos_x, pos_y) = (x, y)
                if self.walker.word_index == word_index and self.walker.syllable_index == syllable_index:
                    surface = BigFont.render(syllable, True, word.color)
                    big_rect = surface.get_rect()
                    pos_x += (rect.width - big_rect.width) / 2.0
                    pos_y += (rect.height - big_rect.height) / 2.0
                self.screen.blit(surface, (pos_x, pos_y))
                x += rect.width + 9
            x += 18

    def draw_video_frame(self):
        # Calculate the current frame index based on audio playback position
        current_frame_index = int(self.current_time * self.video_frame_rate)

        if current_frame_index != self.last_frame_index:
            # Read new frame
            successful, frame = self.video_capture.read()
            if successful:
                frame = cv2.flip(frame, 1)  # Flip horizontally to unmirror
                frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                frame = np.rot90(frame)  # Rotate frame if necessary
                frame = pygame.surfarray.make_surface(frame)
                self.screen.blit(frame, (0, 0))
                self.last_frame_index = current_frame_index


