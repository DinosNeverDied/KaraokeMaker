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
from VerseDisplay import VerseDisplay
from Helper import *
from pygame.font import Font
from CruelAngelThesisVerses import Verses

class KaraokerMaker:

    def __init__(self, verses):

        self.verses = verses
        self.running = True
        self.current_time = 0
        self.show_lyrics = True # For temporary disabling lyrics
        self.video_enabled = False # keep?

        pygame.init()
        pygame.mixer.init()
        pygame.display.set_caption('Karaoke Maker')
        self.clock = pygame.time.Clock()
            
        # Get the directory of the workspace directory and config
        self.workspace_directory = os.path.dirname(os.path.abspath(__file__))
        self.config_path = path.join(self.workspace_directory, "config.json")
        self.config = Config(self.config_path)
        self.config_change_timestamp = os.stat(self.config_path).st_mtime

        if self.config.show_buttons:
            button_font = Font(self.config.font_path, 16)
            button_size = (100, 30)
            self.button_restart = Button("Restart", button_font, lambda: self.reset(), position=(0, 0), size=button_size)
            self.button_config = Button("Open config", button_font, lambda: os.startfile(self.config_path), position=(100, 0), size=button_size)
            self.button_play = Button("Pause", button_font, lambda: self.play_or_pause(), position=(200, 0), size=button_size)
            self.button_mute = Button("Mute" if self.config.sound_enabled else "Unmute", button_font, lambda: self.mute_or_unmute(), position=(300, 0), size=button_size)
            self.buttons = [self.button_restart, self.button_config, self.button_play, self.button_mute]
        else:
            self.buttons = []
            
        self.reset()

    def play_or_pause(self):
        if self.button_play.text == "Play":
            pygame.mixer.music.unpause()
            self.button_play.text = "Pause"
        else:
            pygame.mixer.music.pause()
            self.button_play.text = "Play"

    def mute_or_unmute(self):
        if self.button_mute.text == "Unmute":
            print("Pos", pygame.mixer.music.get_pos())
            # Start playing if not started yet
            if pygame.mixer.music.get_pos() == -1:
                pygame.mixer.music.play()
            self.config.sound_enabled = True
            self.button_mute.text = "Mute"
        else:
            self.config.sound_enabled = False
            self.button_mute.text = "Unmute"
        # self.config.save()
        self.set_volume()


    def reset(self):
        # Load config
        self.config = Config(self.config_path)

        # Get the media paths
        audio_path = path.join(self.workspace_directory, self.config.audio_path)
        video_path = path.join(self.workspace_directory, self.config.video_output_path)

        # Set the size of the applciation and the background
        self.set_size_and_background()

        # Initialize video playback
        if self.video_enabled:
            self.video_capture = cv2.VideoCapture(video_path)
            self.video_frame_rate = 30  # Adjust to match your video's frame rate
            self.current_time = 0
        self.last_frame_index = -1  # Initialize to an invalid index

        # Initialize audio playback
        pygame.mixer.music.load(audio_path)
        if self.config.sound_enabled:
            pygame.mixer.music.play()
        self.set_volume()

        # Setup waveform
        if self.config.waveform_enabled:
            self.waveform = Waveform(self.screen, self.config, audio_path, 5)

        # Setup lyrics drawer
        self.lyrics_display = VerseDisplay(self.screen, self.config, self.verses)

        # Main loop
        while self.running:
            self.handle_events()
            self.update()
            self.draw()
            pygame.display.update()
            self.clock.tick(30)  # Adjust the fps for playback speed

    def set_size_and_background(self):
        self.window_size = (self.config.window_width, self.config.window_height)
        self.screen = pygame.display.set_mode(self.window_size)  # Set the window dimensions
        image_path = path.join(self.workspace_directory, self.config.background_image_path)
        self.background_image = pygame.transform.scale(pygame.image.load(image_path), self.window_size)
        self.background_image.set_alpha(self.config.background_alpha)

    def set_volume(self):
        pygame.mixer.music.set_volume(self.config.volume if self.config.sound_enabled else 0)

    def update(self):
        """ All logic before drawing here """
        self.current_time = pygame.mixer.music.get_pos() / 1000  # in seconds
        self.check_for_config_change()

    def check_for_config_change(self):
        """ Checks if the change timestamp of the config changed. """
        stamp = os.stat(self.config_path).st_mtime
        if stamp != self.config_change_timestamp:
            self.config_change_timestamp = stamp

            print("Config changed. Reloading config.")
            self.reload_config()

    def reload_config(self):
        self.config = Config(self.config_path)
        self.set_size_and_background()
        self.lyrics_display.update_config(self.config)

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
            self.lyrics_display.draw_on_parent()

        # Draw the waveform
        if self.config.waveform_enabled:
            self.waveform.update(self.current_time)
            self.waveform.draw_on_parent((0, self.config.window_height - self.waveform.height))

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
        elif button == 2: # Middle mouse click
            self.toggle_lyrics_visibility()
        elif button == 3: # Rightclick
            self.advance_verse()
        # elif button == 4:
        #     # Mouse scroll up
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
            self.lyrics_display.reset()
        if key == K_RIGHT:
            self.advance_syllable()
        if key == K_DOWN:
            self.toggle_lyrics_visibility()
        if key == K_UP:
            # Go to next line immediatly
            self.show_lyrics = True
            self.lyrics_display.advance_verse()

    def advance_verse(self):
        # Go one verse forward
        self.show_lyrics = True
        self.lyrics_display.advance_verse()

        # Update lyrics_drawer
        self.lyrics_display.update()

    def retreat_syllable(self):
        # Go one syllable backward
        self.show_lyrics = True
        self.lyrics_display.retreat_syllable()

        # To do (markers but be conencted to verses I guess)
        # if self.waveform.marker_times:
        #     self.waveform.marker_times.pop()

        # Update lyrics_drawer
        self.lyrics_display.update()

    def advance_syllable(self):
        # Go one syllable forward
        self.show_lyrics = True
        self.lyrics_display.advance_syllable()

        if self.config.waveform_enabled:
            self.waveform.marker_times.append(self.current_time)

        # Update lyrics_drawer
        self.lyrics_display.update()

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

# Run the application
karaoker_maker = KaraokerMaker(Verses)

