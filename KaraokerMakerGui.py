import librosa.display
import pygame
from pygame.locals import QUIT, KEYDOWN, K_SPACE, K_LEFT, K_RIGHT, K_DOWN, K_UP
import cv2
import numpy as np
from datetime import datetime
from math import floor, ceil
import os
from os import path
from Button import Button
from Config import Config
from Waveform import Waveform
from LyricsDisplay import LyricsDisplay
from Helper import *
from pygame.font import Font

class KaraokerMakerGui:

    def __init__(self, verses):

        self.show_lyrics_right_from_start = True
        self.show_lyrics = True
        self.running = True
        self.video_enabled = False

        pygame.init()
            
        font = Font()
        button1 = Button("Restart", (100, 100), (200, 80), Black, White, font, lambda: print("JO"))
        button2 = Button("Button 2", (100, 200), (200, 80), Black, White, font)
        button3 = Button("Button 3", (100, 300), (200, 80), Black, White, font)
        self.buttons = [button1, button2, button3]

        # Get the directory of the current Python file
        Current_Directory = os.path.dirname(os.path.abspath(__file__))
        self.config = Config(path.join(Current_Directory, "config.json"))
        window_size = (self.config.window_width, self.config.window_height)
        waveform_height = self.config.window_height // 4

        Audio_Path = path.join(Current_Directory, self.config.audio_path)
        Video_Path = path.join(Current_Directory, self.config.video_output_path)
        BackgroundImagePath = path.join(Current_Directory, self.config.background_image_path)
        
        pygame.display.set_caption('Karaoke Maker')
        self.screen = pygame.display.set_mode(window_size)  # Set the window dimensions
        self.clock = pygame.time.Clock()

        self.background_image = pygame.transform.scale(pygame.image.load(BackgroundImagePath), window_size)
        self.background_image.set_alpha(self.config.background_alpha)

        # Initialize video playback
        if self.video_enabled:
            self.video_capture = cv2.VideoCapture(Video_Path)
            self.video_frame_rate = 30  # Adjust to match your video's frame rate
            self.current_time = 0

        # Initialize audio playback
        pygame.mixer.init()
        pygame.mixer.music.load(Audio_Path)
        pygame.mixer.music.set_volume(self.config.volume)
        if self.config.sound_enabled:
            pygame.mixer.music.play()

        self.last_frame_index = -1  # Initialize to an invalid index

        self.lyrics_drawer = LyricsDisplay(self.config, verses)
        if self.config.show_waveform:
            self.waveform = Waveform(
                Audio_Path, self.config.window_height, waveform_height)

        if self.show_lyrics_right_from_start:
            self.lyrics_drawer.update()

        while self.running:
            self.handle_events()
            self.update()
            self.draw()
            pygame.display.update()
            self.clock.tick(30)  # Adjust the fps for playback speed


    def update(self):
        self.current_time = pygame.mixer.music.get_pos() / 1000  # in seconds

    def draw(self):
        # # Reset the screen to black
        # self.screen.fill(Black)
        # Draw background
        self.screen.blit(self.background_image, (0, 0))  # Use (0, 0) to position it at the top-left corner

        for button in self.buttons:
            button.draw(self.screen)

        if self.show_lyrics:
            self.lyrics_drawer.draw(self.screen)

        # Draw the waveform
        if self.config.show_waveform:
            self.waveform.draw(self.screen, max(0, self.current_time), 5)

        if self.video_enabled:
            self.draw_video_frame()

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == QUIT:
                self.running = False
            elif event.type == pygame.MOUSEBUTTONDOWN:
                self.process_mouse_input(event.button, event.pos)
            elif event.type == KEYDOWN:
                self.process_key_input(event.key)

    def process_mouse_input(self, button, position):
        if button == 1: # Leftclick
            self.advance_syllable()
            for button in self.buttons:
                button.check_click(position)

        elif button == 3: # Rightclick
            self.advance_verse()
        elif button == 4:
            # Mouse scroll up
            self.toggle_lyrics_visibility()
            # self.lyrics_drawer.advance_verse()
        elif button == 5:
            # Mouse scroll down
            self.advance_syllable()

    def process_key_input(self, key):
        if key == K_LEFT:
            # Reset
            self.lyrics_drawer.reset()
        if key == K_RIGHT:
            self.advance_syllable()
        if key == K_DOWN:
            self.toggle_lyrics_visibility()
        if key == K_UP:
            # Go to next line immediatly
            self.show_lyrics = True
            self.lyrics_drawer.advance_verse()

    def advance_verse(self):
        # Go one verse forward
        self.show_lyrics = True
        self.lyrics_drawer.advance_verse()

        # Update lyrics_drawer
        self.lyrics_drawer.update()

    def advance_syllable(self):
        # Go one syllable forward
        self.show_lyrics = True
        self.lyrics_drawer.advance_syllable()

        # Update lyrics_drawer
        self.lyrics_drawer.update()

    # Disable lyrics visually
    def toggle_lyrics_visibility(self):
        self.show_lyrics = not self.show_lyrics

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