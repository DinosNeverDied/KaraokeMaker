import json
from os import path

class PropertyMeta(type):
    def __new__(_class, name, bases, dictionary):
        for name, default_value in dictionary.get('properties', {}).items():
            def getter(self, name=name):
                return self.value_by_name.get(name, default_value)
            
            def setter(self, value, name=name):
                self.value_by_name[name] = value
            
            dictionary[name] = property(getter, setter) 
        return super(PropertyMeta, _class).__new__(_class, name, bases, dictionary)

class Config(metaclass=PropertyMeta):
    """Config of the KaraokeMakerGui"""
    properties = {
        # Audio, background and output
        "video_output_path": "Output.mp4",
        # Font
        "font_path": "Font/NotoSans-Light.ttf",
        "highlight_font_path": "Font/NotoSans-Bold.ttf",
        "font_size": 40,
        "font_size_highlight_multiplier": 1.1,
        "font_size_english_multiplier": 0.85,
        "lyrics_screen_width": 0.7, # 1 = full width
        "max_unhighlighted_font_size": 100,
        "space_distance_japanese_multiplier": 0.15,
        "space_distance_english_multiplier": 0.2,
        "distance_between_lines_multiplier": 1.1,
        "lyrics_drawing_height_portion": 0.7,
        # Sound
        "sound_enabled": True,
        "volume": 0.5,
        "audio_path": "The Cruel Angel's Thesis.mp3",
        # Window and background
        "background_image_path": r"Background\Gang.jpg",
        "window_width": 1920,
        "window_height": 1080,
        "background_alpha": 128,
        "text_distance_from_border": 200,
        "show_ui": False,
        # UC
        "show_buttons": False,
        "waveform_enabled": False,
        "verse_starting_sign": "—",
        # Settings
        "color_distance_from_white": True,
        "starting_verse_index": 0,
        "immediately_highlight_first_syllable": True,
        "in_replay_mode": False,
        "replay_json_path": "Replay.json",
        "replay_delay": 0.500,
        "audio_speed": 1,
        "fade_in_time": 2,
        "fade_out_time": 2,
    }

    # Composited properties
    # highlight_font_size = property(lambda self: self.font_size + self.font_size_increment)

    def __init__(self, json_path):
        self.json_path = json_path
        self.script_directory = path.dirname(path.abspath(__file__))

        try:
            with open(self.json_path, 'r', encoding='utf-8') as file:
                self.value_by_name = json.load(file)
        except FileNotFoundError:
            # If the file doesn't exist, create a default config
            self.value_by_name = {}

    def get_absolute_path(self, relative_path: str):
        """ Joins the current working directory with the relative path. """
        return path.join(self.script_directory, relative_path)
    
    def save(self):
        with open(self.json_path, 'w', encoding='utf-8') as file:
            json.dump(self.value_by_name, file, indent=4)






