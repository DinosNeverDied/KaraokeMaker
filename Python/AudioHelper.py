from scipy.signal import butter
from pygame.locals import *
import numpy as np
from os import path
from Helper import *
from os.path import join, exists
from pydub import AudioSegment
import wave
import json
from vosk import Model, KaldiRecognizer
from logging import *
from scipy.signal import lfilter


def return_mp3_with_changed_tempo(path, speed=2, appendix="_changed_tempo"):
    """Returns new path"""
    sound = AudioSegment.from_file(path)
    half_speed_sound = sound._spawn(
        sound.raw_data, overrides={"frame_rate": int(sound.frame_rate * speed)}
    )
    new_path = path + appendix
    half_speed_sound.export(new_path)
    return new_path


# music_folder = "Music"
# mp3_path = join(music_folder, "The Cruel Angel's Thesis short.mp3")
# wave_path = join(music_folder, "Temp.wav")
# filtered_wave_path = join(music_folder, "Filtered.wav")

# if not exists(wave_path):
#     convert_mp3_to_wave(mp3_path, wave_path)

# if True:#not exists(filtered_wave_path):
#     bandpass_filter_wave_file(wave_path, filtered_wave_path, 500, 4000)

# text = get_japanese_from_wave(wave_path)


def butter_bandpass(lower_frequency, upper_frequency, sampling_rate, order=5):
    return butter(
        order, [lower_frequency, upper_frequency], fs=sampling_rate, btype="band"
    )


def butter_bandpass_filter(
    data, lower_frequency, upper_frequency, sampling_rate, order=5
):
    b, a = butter_bandpass(lower_frequency, upper_frequency, sampling_rate, order=order)
    y = lfilter(b, a, data)
    return y


def convert_mp3_to_wave(mp3_path, wave_path):
    song = AudioSegment.from_mp3(mp3_path)
    song = song.set_channels(1)
    # song = song.set_frame_rate(16000)
    song.export(wave_path, format="wav")


def bandpass_filter_wave_file(
    wave_input_path,
    wave_output_path,
    lower_frequency: int,
    upper_frequency: int,
    order=5,
):
    wave_file = wave.open(wave_input_path, "rb")

    # Get sampling rate
    sampling_rate = wave_file.getframerate()

    # Read the data
    data = wave_file.readframes(-1)  # Read all frames
    data = np.frombuffer(data, dtype=np.int16)  # Convert to NumPy array

    # Apply the bandpass
    filtered_audio = butter_bandpass_filter(
        data, lower_frequency, upper_frequency, sampling_rate, order
    )

    # Optionally, save the filtered audio as a new wave file
    with wave.open(wave_output_path, "wb") as filtered_wave_file:
        filtered_wave_file.setparams(wave_file.getparams())
        filtered_wave_file.writeframes(filtered_audio.tobytes())

    # Close the wave file
    wave_file.close()


def get_japanese_from_wave(wave_path):
    model_path = "vosk-model-ja-0.22"
    model = Model(model_path)
    wave_file = wave.open(wave_path, "rb")
    sampling_rate = wave_file.getframerate()

    recognizer = KaldiRecognizer(model, wave_file.getframerate())
    recognizer.SetWords(True)
    text = ""
    while True:
        seconds = 10
        data = wave_file.readframes(seconds * sampling_rate)
        if len(data) == 0:
            break
        if recognizer.AcceptWaveform(data):
            result = recognizer.Result()
            text += result
    info(f"Text: {text}")
    return text
