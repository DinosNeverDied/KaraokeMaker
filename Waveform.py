
import pygame
import librosa

Transparent = (0, 0, 0, 0)
White = (255, 255, 255)
Blue = (0, 0, 255)
Green = (0, 255, 0)
Black = (0, 0, 0)


class Waveform:
    """ Shows a music waveform using amplitudes of an audio file. """

    def __init__(self, audio_path, width, height):

        self.amplitudes, self.sample_rate = librosa.load(audio_path)
        self.sample_time_delta = 1 / self.sample_rate
        self.duration = librosa.get_duration(
            y=self.amplitudes, sr=self.sample_rate)
        self.sample_count = len(self.amplitudes)
        self.color_waveform = (255, 255, 255)
        self.color_cursor = (255, 0, 0)
        self.last_background_draw_time = -1

        self.width = width
        self.height = height

        # Can improve performance by searching an optimal pixel format
        self.surface_waveform = pygame.Surface(
            (width, height), pygame.SRCALPHA, 32).convert_alpha()
        self.surface_cursor = pygame.Surface(
            (width, height), pygame.SRCALPHA, 32).convert_alpha()

    def update(self):
        pass

    def draw(self, screen, current_time, waveform_duration):

        # Redraw the waveform
        if current_time > self.last_background_draw_time + 5:

            points = []
            for x in range(self.width):
                portion = x / self.width
                time = current_time + portion * waveform_duration
                index = int(time / self.sample_time_delta)
                amplitude = float(self.amplitudes[index])
                y = 0.5 * self.height * (1 + amplitude)
                points.append((x, y))

            assert (len(points) > 0)

            self.surface_waveform.fill(Transparent)
            pygame.draw.lines(self.surface_waveform,
                              self.color_waveform, False, points, 1)

            self.last_background_draw_time = current_time

        # Redraw the cursor
        x = (current_time - self.last_background_draw_time) / \
            waveform_duration * self.width
        self.surface_cursor.fill(Transparent)
        pygame.draw.line(self.surface_cursor, self.color_cursor,
                         (x, 0), (x, self.height), 2)

        position = (0, 600 - self.height)  # Draw at bottom
        screen.blit(self.surface_waveform, position)
        screen.blit(self.surface_cursor, position)
