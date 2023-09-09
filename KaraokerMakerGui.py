import librosa.display
import matplotlib.pyplot as plt
import pygame
from pygame.locals import QUIT
import cv2
import numpy as np
from datetime import datetime
from math import floor, ceil

def calculate_average(float_list):
    # Check if the list is empty to avoid division by zero
    if len(float_list) == 0:
        return 0.0  # Return 0.0 as the average for an empty list

    # Calculate the average
    average = sum(float_list) / len(float_list)
    return average

Audio_Path = r"E:\Coding\KaraokeMaker\The Cruel Angel's Thesis.mp3"
Video_Path = r"E:\Coding\KaraokeMaker\Output.mp4"
Window_Height = 600
Window_Width = 1200
Window_Size = (Window_Width, Window_Height)
Sound_Enabled = False
Sound_Enabled = True
Sampling_Rate = 1000.0

class Waveform:
    """ Shows a music waveform using amplitudes of an audio file. """

    def __init__(self, audio_path):

        self.amplitudes, self.sample_rate = librosa.load(audio_path)
        self.color = (255, 255, 255)
        self.width_in_seconds = 5.0
        self.index_delta = int(self.width_in_seconds * self.sample_rate)
        self.pixels_per_index = 1.0 * Window_Width / self.index_delta
        self.last_render_time = -1
        self.duration = librosa.get_duration(
            y=self.amplitudes, sr=self.sample_rate)
        self.sample_count = len(self.amplitudes)
        self.downsample_to_dict()

    def update(self):
        # Handle user input for scrolling here (e.g., arrow keys, mouse scroll)
        # Update self.start_frame and self.end_frame accordingly
        pass

    def downsample_to_dict(self):

        # Get indexes to take sample each ms
        indexes = []
        # Multiply by 0.5 in order to make sure that no integer is left out
        increment = 0.5 * self.sample_rate / Sampling_Rate
        for i in range(int(Sampling_Rate * self.duration / 0.5)):
            indexes.append(int(i * increment))

        # Take samples
        self.y_by_ms = {}
        ms_per_sample = Sampling_Rate / self.sample_rate  # Milliseconds per audio sample
        for index in indexes:
            time_ms = int(index * ms_per_sample)
            amplitude = self.amplitudes[index]
            self.y_by_ms[time_ms] = (Window_Height / 2.0) * (1 + amplitude)
        x=0

    def render(self, screen, current_time, duration):

        # line_x = int((current_time / duration) * Window_Width)
        # pygame.draw.line(screen, (255, 0, 0), (line_x, 0), (line_x, Window_Height), 2)

        if current_time <= self.last_render_time + 5:
            return
        
        screen.fill((0, 0, 0))

        points = []
        for x in range(Window_Width):
            portion = x / Window_Width
            time = current_time + portion * duration
            
            time_ms = Sampling_Rate * time
            lower_ms = floor(time_ms)
            upper_ms = ceil(time_ms)
            lower_y = self.y_by_ms[lower_ms]
            upper_y = self.y_by_ms[upper_ms]

            ratio = time_ms - lower_ms
            y = ratio * lower_y + (1 - ratio) * upper_y

            points.append((x, y))

        pygame.draw.lines(screen, self.color, False, points, 1)

        self.last_render_time = current_time
        # print(datetime.now(), "\n\n")




class KaraokerMakerGui:

    def __init__(self):
        self.running = True
        pygame.init()
        pygame.display.set_caption('Karaoke Maker')
        self.screen = pygame.display.set_mode(Window_Size)  # Set the window dimensions
        self.clock = pygame.time.Clock()

        # Initialize video playback
        self.cap = cv2.VideoCapture(Video_Path)
        self.video_frame_rate = 30  # Adjust to match your video's frame rate
        self.current_time = 0

        # Initialize audio playback
        pygame.mixer.init()
        pygame.mixer.music.load(Audio_Path)
        # Adjust audio volume here
        pygame.mixer.music.set_volume(0.5 if Sound_Enabled else 0.0)
        pygame.mixer.music.play()

        self.last_frame_index = -1  # Initialize to an invalid index

        self.waveform = Waveform(Audio_Path)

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

    def update(self):
        # Calculate the current frame index based on audio playback position
        self.current_time = pygame.mixer.music.get_pos() / 1000  # in seconds
        current_frame_index = int(self.current_time * self.video_frame_rate)

        if current_frame_index != self.last_frame_index:
            # Read new frame data
            ret, frame = self.cap.read()
            if ret:
                frame = cv2.flip(frame, 1)  # Flip horizontally to unmirror
                frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                frame = np.rot90(frame)  # Rotate frame if necessary
                frame = pygame.surfarray.make_surface(frame)
                self.screen.blit(frame, (0, 0))
                self.last_frame_index = current_frame_index

    def draw(self):
        # Call the render method of the waveform
        self.waveform.render(self.screen, max(0, self.current_time), 5)


# # Create a waveform image
# plt.figure(figsize=(16, 2))
# librosa.display.waveshow(y, sr=sr)
# plt.axis('off')  # Remove axis labels
# plt.savefig('audio_waveform.png', bbox_inches='tight',
#             pad_inches=0, transparent=True, dpi=100)
