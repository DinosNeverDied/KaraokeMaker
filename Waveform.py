from SurfaceObject import SurfaceObject
import pygame
import librosa
from pygame import *
from Helper import *

class Waveform(SurfaceObject):
    """ Shows a music waveform using amplitudes of an audio file. """

    def __init__(self, screen, config, audio_path, duration_to_show):
        self.width = config.window_width
        self.height = 0.25 * config.window_height
        super().__init__(screen, self.width, self.height)

        self.marker_times = []

        self.config = config
        self.amplitudes, self.sample_rate = librosa.load(audio_path)
        self.duration_to_show = duration_to_show

        self.marker_width = 2
        self.cursor_width = 3

        self.sample_time_delta = 1 / self.sample_rate
        self.duration = librosa.get_duration(
            y=self.amplitudes, sr=self.sample_rate)
        self.sample_count = len(self.amplitudes)
        self.color_waveform = Light
        self.color_cursor = (255, 55, 55)
        self.color_marker = Gray
        self.last_background_draw_time = -1

        # Can improve performance by searching an optimal pixel format
        self.surface_waveform = pygame.Surface(
            (self.width, self.height), pygame.SRCALPHA, 32).convert_alpha()
        self.surface_cursor = pygame.Surface(
            (self.width, self.height), pygame.SRCALPHA, 32).convert_alpha()

    def update(self, current_time):
        
        self.surface.fill(Transparent)
        
        current_time = max(0, current_time)

        # Redraw the waveform
        if current_time > self.last_background_draw_time + 5:

            points = []
            for x in range(self.width):
                portion = x / self.width
                time = current_time + portion * self.duration_to_show
                index = int(time / self.sample_time_delta)
                amplitude = float(self.amplitudes[index])
                y = 0.5 * self.height * (1 + amplitude)
                points.append((x, y))

            assert (len(points) > 0)

            self.surface_waveform.fill(Transparent)
            pygame.draw.lines(self.surface_waveform,
                              self.color_waveform, False, points, 1)

            self.last_background_draw_time = current_time

        self.surface_cursor.fill(Transparent)

        # Redraw the cursor
        self.blit_line(current_time, self.cursor_width, self. color_cursor)

        for time in self.marker_times:
            self.blit_line(time, self.marker_width, self. color_marker)

        self.blit(self.surface_waveform)
        self.blit(self.surface_cursor)

    def blit_line(self, time: float, width: int, color: Color):
            x = (time - self.last_background_draw_time) / \
                self.duration_to_show * self.width
            draw.line(self.surface_cursor, color,
                         (x, 0), (x, self.height), width)
