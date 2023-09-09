import librosa.display
import matplotlib.pyplot as plt
import pygame
from pygame.locals import QUIT
import cv2
import numpy as np
from datetime import datetime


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

class Waveform:
    """ Shows a music waveform using amplitudes of an audio file. """

    def __init__(self, audio_path):

        self.audio_data, self.sample_rate = librosa.load(audio_path)
        self.color = (255, 255, 255)
        self.width_in_seconds = 5.0
        self.index_delta = int(self.width_in_seconds * self.sample_rate)
        self.pixels_per_index = 1.0 * Window_Width / self.index_delta
        self.last_render_time = -1
        # self.duration_seconds = librosa.get_duration(y=audio_data, sr=sample_rate)
        # sample_count = len(self.audio_data)
        self.get_all_points()

    def update(self):
        # Handle user input for scrolling here (e.g., arrow keys, mouse scroll)
        # Update self.start_frame and self.end_frame accordingly
        pass


    def get_all_points(self):
        time_delta = 1.0 / self.sample_rate
        indices = np.arange(0, len(self.audio_data), 21)
        times = indices * time_delta
        amplitudes = ((Window_Height / 2.0) *
                    (1 + self.audio_data[indices])).astype(int)
        points = list(zip(times, amplitudes))
        return points

    def render(self, screen, current_time_seconds):
        
        # Return if just rendered
        if current_time_seconds < self.last_render_time + 0.1:
            return
        self.last_render_time = current_time_seconds

        screen.fill((0, 0, 0))  # Clear the screen

        start_index = int(current_time_seconds * self.sample_rate)
        start_index = max(start_index, 0)  # Clamp start_frame at 0

        end_index = int((current_time_seconds + self.width_in_seconds) * self.sample_rate)
        end_index = min(end_index, len(self.audio_data))  # Clamp end_frame at the length of audio_data

        # Extract the current segment of waveform amplitudes for rendering
        amplitudes = self.audio_data[start_index : end_index]

        # Render the waveform
        print(datetime.now())
        # previous_x = -1
        # for index_in_segment, amplitude in enumerate(segment):
        #     if amplitude != 0:
        #         x = int(index_in_segment * self.pixels_per_index)  # Adjust x-coordinate for rendering

        #         if x == previous_x:
        #             continue

        #         y = int((Window_Height / 2.0) * (1 + amplitude))
        #         pygame.draw.line(screen,
        #                         self.color,
        #                         start_pos=(x, Window_Height / 2.0),
        #                         end_pos=(x, y),
        #                         width = 1)
        #         # print("Draw line at", x, "to", y)
        #         previous_x = x

        # previous_x = -1
        # points = []
        # amps = []
        # for index, amplitude in enumerate(amplitudes):
        #     x = int(index * self.pixels_per_index)

        #     amps.append(abs(float(amplitude)))
        #     # Add a point only each one/two pixels
        #     if x >= previous_x + 1: 
        #         y = int((Window_Height / 2.0) * (1 + calculate_average(amps)))
        #         amps.clear()
        #         points.append((x, y))
        #     previous_x = x

        points = []
        for index, amplitude in enumerate(amplitudes):
            if index % 10 == 0:
                x = int(index * self.pixels_per_index)
                y = int((Window_Height / 2.0) * (1 + amplitude))
                points.append((x, y))
        pygame.draw.lines(screen, self.color, False, points, 1)  

        print(datetime.now(), "\n\n")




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
        pygame.mixer.music.set_volume(0.5)  # Adjust audio volume here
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
        self.waveform.render(self.screen,  self.current_time)


# # Create a waveform image
# plt.figure(figsize=(16, 2))
# librosa.display.waveshow(y, sr=sr)
# plt.axis('off')  # Remove axis labels
# plt.savefig('audio_waveform.png', bbox_inches='tight',
#             pad_inches=0, transparent=True, dpi=100)
