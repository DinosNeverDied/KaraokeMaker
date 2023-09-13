import librosa.display
import matplotlib.pyplot as plt
import pygame
from pygame.locals import QUIT
import cv2
import numpy as np
from datetime import datetime
from math import floor, ceil

Audio_Path = r"E:\Coding\KaraokeMaker\The Cruel Angel's Thesis.mp3"
Video_Path = r"E:\Coding\KaraokeMaker\Output.mp4"
Window_Height = 600
Window_Width = 1200
Quarter_Window_Height = 0.25 * Window_Height
Half_Window_Height = 0.5 * Window_Height
Window_Size = (Window_Width, Window_Height)
Sound_Enabled = False
Sound_Enabled = True
Sampling_Rate = 1000.0
Transparent = (0, 0, 0, 0)
Blue = (0, 0, 255)
Green = (0, 255, 0)
Black = (0, 0, 0)

class Waveform:
    """ Shows a music waveform using amplitudes of an audio file. """

    def __init__(self, audio_path):

        self.amplitudes, self.sample_rate = librosa.load(audio_path)
        self.sample_time_delta = 1 / self.sample_rate
        self.duration = librosa.get_duration(
            y=self.amplitudes, sr=self.sample_rate)
        self.sample_count = len(self.amplitudes)
        self.color_waveform = (255, 255, 255)
        self.color_cursor = (255, 0, 0)
        self.last_render_time = -1

        self.height = Quarter_Window_Height

        self.surface_waveform = pygame.Surface((Window_Width, self.height), pygame.SRCALPHA, 32).convert_alpha() # Can improve performance by searching an optimal pixel format
        self.surface_cursor = pygame.Surface((Window_Width, self.height), pygame.SRCALPHA, 32).convert_alpha()

    def update(self):
        pass

    def draw(self, screen, current_time, waveform_duration):

        # Redraw the waveform
        if current_time > self.last_render_time + 5:

            points = []
            for x in range(Window_Width):
                portion = x / Window_Width
                time = current_time + portion * waveform_duration
                index = int(time / self.sample_time_delta)
                amplitude = float(self.amplitudes[index])
                y = 0.5 * self.height * (1 + amplitude)
                points.append((x, y))

            self.surface_waveform.fill(Transparent)
            pygame.draw.lines(self.surface_waveform , self.color_waveform, False, points, 1)

            self.last_render_time = current_time


        # Redraw the cursor
        x = (current_time - self.last_render_time) / waveform_duration * Window_Width
        self.surface_cursor.fill(Transparent)
        pygame.draw.line(self.surface_cursor, self.color_cursor, (x, 0), (x, self.height), 2)

        position = (0, Window_Height- self.height) # Draw at bottom
        screen.blit(self.surface_waveform, position)
        screen.blit(self.surface_cursor, position)

        # print(datetime.now(), "\n\n")




class KaraokerMakerGui:

    def __init__(self):
        self.running = True
        pygame.init()
        pygame.display.set_caption('Karaoke Maker')
        self.screen = pygame.display.set_mode(Window_Size)  # Set the window dimensions
        self.clock = pygame.time.Clock()

        # Initialize video playback
        self.video_capture = cv2.VideoCapture(Video_Path)
        self.video_frame_rate = 30  # Adjust to match your video's frame rate
        self.current_time = 0

        # Initialize audio playback
        pygame.mixer.init()
        pygame.mixer.music.load(Audio_Path)
        pygame.mixer.music.set_volume(0.5 if Sound_Enabled else 0.0)
        pygame.mixer.music.play()

        self.last_frame_index = -1  # Initialize to an invalid index

        self.waveform = Waveform(Audio_Path)

        while self.running:
            self.handle_events()
            self.draw()
            pygame.display.update()
            self.clock.tick(30)  # Adjust the fps for playback speed

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == QUIT:
                self.running = False

    def draw(self):
    
        # Reset the screen to black
        self.screen.fill(Black)

        self.draw_frame()

        # Draw the waveform
        # self.waveform.draw(self.screen, max(0, self.current_time), 5)

    def draw_frame(self):
        # Calculate the current frame index based on audio playback position
        self.current_time = pygame.mixer.music.get_pos() / 1000  # in seconds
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