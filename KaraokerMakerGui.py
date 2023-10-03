import librosa.display
import pygame
# from pygame.locals import QUIT, KEYDOWN, K_SPACE, K_LEFT, K_RIGHT, K_DOWN, K_UP
from pygame.locals import *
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

        self.verses = verses
        self.show_lyrics_right_from_start = True
        self.show_lyrics = True
        self.running = True
        self.video_enabled = False
        self.current_time = 0

        pygame.init()
        pygame.mixer.init()
        pygame.display.set_caption('Karaoke Maker')
        self.clock = pygame.time.Clock()
            
        # Get the directory of the workspace directory and config
        self.workspace_directory = os.path.dirname(os.path.abspath(__file__))
        self.config_path = path.join(self.workspace_directory, "config.json")
        self.config = Config(self.config_path)

        # Init ui
        font = Font(self.config.font_path, 16)
        button_size = (100, 30)
        button1 = Button("Restart", font, lambda: self.reset(), position=(0, 0), size=button_size)
        button2 = Button("Open config", font, lambda: os.startfile(self.config_path), position=(100, 0), size=button_size)
        button3 = Button("Test", font, lambda: print("3"), position=(200, 0), size=button_size)
        self.buttons = [button1, button2, button3]

        self.reset()

    def reset(self):
        # Reload config
        self.config = Config(self.config_path)

        # Get the media paths
        Audio_Path = path.join(self.workspace_directory, self.config.audio_path)
        Video_Path = path.join(self.workspace_directory, self.config.video_output_path)
        BackgroundImagePath = path.join(self.workspace_directory, self.config.background_image_path)

        # Set the sizes of the applciation and the background
        window_size = (self.config.window_width, self.config.window_height)
        waveform_height = self.config.window_height // 4
        self.screen = pygame.display.set_mode(window_size)  # Set the window dimensions
        self.background_image = pygame.transform.scale(pygame.image.load(BackgroundImagePath), window_size)
        self.background_image.set_alpha(self.config.background_alpha)

        # Initialize video playback
        if self.video_enabled:
            self.video_capture = cv2.VideoCapture(Video_Path)
            self.video_frame_rate = 30  # Adjust to match your video's frame rate
            self.current_time = 0
        self.last_frame_index = -1  # Initialize to an invalid index

        # Initialize audio playback
        pygame.mixer.music.load(Audio_Path)
        pygame.mixer.music.set_volume(self.config.volume)
        if self.config.sound_enabled:
            pygame.mixer.music.play()

        # Setup waveform
        if self.config.show_waveform:
            self.waveform = Waveform(self.screen, self.config, Audio_Path, 5)

        # Setup lyrics drawer
        self.lyrics_drawer = LyricsDisplay(self.screen, self.config, self.verses)
        if self.show_lyrics_right_from_start:
            self.lyrics_drawer.update()

        # Main loop
        while self.running:
            self.handle_events()
            self.update()
            self.draw()
            pygame.display.update()
            self.clock.tick(30)  # Adjust the fps for playback speed

    def update(self):
        """ All logic before drawing here """
        self.current_time = pygame.mixer.music.get_pos() / 1000  # in seconds

    def draw(self):
        """ All drawing here. """
        # Reset the screen to black
        self.screen.fill(Black)

        # Draw background
        self.screen.blit(self.background_image, (0, 0))  # Use (0, 0) to position it at the top-left corner

        # Draw buttons
        for button in self.buttons:
            button.draw(self.screen)

        # Draw lyrics
        if self.show_lyrics:
            self.lyrics_drawer.draw()

        # Draw the waveform
        if self.config.show_waveform:
            self.waveform.update(self.current_time)
            self.waveform.draw((0, self.config.window_height - self.waveform.height))

        # Draw video
        if self.video_enabled:
            self.draw_video_frame()

    def handle_events(self):
        """ Handle events/input. """
        for event in pygame.event.get():
            if event.type == QUIT:
                self.running = False
            elif event.type == pygame.MOUSEBUTTONDOWN:
                self.process_mouse_input(event.button, event.pos)
            elif event.type == KEYDOWN:
                self.process_key_input(event.key)

    def process_mouse_input(self, button, position):
        if button == 1: # Leftclick
            for button in self.buttons:
                if button.check_click(position):
                    return # Return when button was clicked
            self.advance_syllable()

        elif button == 3: # Rightclick
            self.advance_verse()
        # elif button == 4:
        #     # Mouse scroll up
        #     self.toggle_lyrics_visibility()
        #     # self.lyrics_drawer.advance_verse()
        elif button == 4:
            # Mouse scroll up
            self.retreat_syllable()
        elif button == 5:
            # Mouse scroll down
            self.advance_syllable()

    def process_key_input(self, key):
        # Escape = Close application
        if key == K_ESCAPE:
            self.running = False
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

    def retreat_syllable(self):
        # Go one syllable backward
        self.show_lyrics = True
        self.lyrics_drawer.retreat_syllable()

        # To do (markers but be conencted to verses I guess)
        # if self.waveform.marker_times:
        #     self.waveform.marker_times.pop()

        # Update lyrics_drawer
        self.lyrics_drawer.update()

    def advance_syllable(self):
        # Go one syllable forward
        self.show_lyrics = True
        self.lyrics_drawer.advance_syllable()

        self.waveform.marker_times.append(self.current_time)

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