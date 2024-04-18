import json
from logging import *
from Helper import *
from varname import nameof


class Config:
    """Config of the KaraokeMakerGui"""

    def __init__(self, json_path):
        self.json_path = json_path
        """ The path of the json when save() is called."""

        self.video_output_path: str = "Output.mp4"
        self.font_path: str = "Font/NotoSans-Light.ttf"
        self.highlight_font_path: str = "Font/NotoSans-Bold.ttf"
        self.font_size: int = 40
        self.font_size_highlight_multiplier: float = 1.1
        self.font_size_english_multiplier: float = 0.85
        self.lyrics_screen_width: float = 0.7  # 1 = full width
        self.max_unhighlighted_font_size: int = 100
        self.space_distance_japanese_multiplier: float = 0.15
        self.space_distance_english_multiplier: float = 0.2
        self.distance_between_lines_multiplier: float = 1.1
        self.lyrics_drawing_height_portion: float = 0.7
        self.sound_enabled: bool = True
        self.audio_volume: float = 1.0
        self.audio_path: str = "The Cruel Angel's Thesis.mp3"
        self.current_project_folder: str = "CruelsAngleThesis"
        self.window_width: int = 1920
        self.window_height: int = 1080
        self.background_alpha: int = 128
        self.text_distance_from_border: int = 200
        self.show_ui: bool = False
        self.show_buttons: bool = False
        self.waveform_enabled: bool = False
        self.verse_starting_sign: str = "—"
        self.color_distance_from_white: bool = True
        self.starting_verse_index: int = 0
        self.immediately_highlight_first_syllable: bool = True
        self.in_replay_mode: bool = False
        self.replay_delay: float = 0.500
        self.audio_speed: float = 1
        self.audio_starting_time: float = 0
        self.fade_in_time: int = 2
        self.fade_out_time: int = 2
        self.max_verse_count: int = 1
        self.default_handled_color: tuple = Gray
        self.default_unhandled_color: tuple = White

        if json_path:
            self.load(json_path)

    def load(self, json_path):
        """Set attributes by using the dictionary from the specified json path."""
        try:
            with open(json_path, "r", encoding="utf-8") as file:
                value_by_name: dict[str, object] = json.load(file)
                for name, value in value_by_name.items():
                    # if name == ""
                    setattr(self, name, value)
                pass
        except FileNotFoundError:
            info(f"Config could not be loaded: {json_path}")

    def save(self):
        """Creates a dictionary from class attributes and saves it as json."""
        value_by_name = {
            attr_name: getattr(self, attr_name)
            for attr_name in dir(self)
            if not callable(getattr(self, attr_name))
            and not attr_name.startswith("__")
            and not attr_name == nameof(self.json_path)
        }

        with open(self.json_path, "w", encoding="utf-8") as file:
            json.dump(value_by_name, file, indent=4)
