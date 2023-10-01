import json
from os import path

class Config:
    """ Config of the KaraokeMakerGui """
    def __init__(self, json_path):
        self.json_path = json_path
        self.script_directory = path.dirname(path.abspath(__file__))

        try:
            with open(self.json_path, 'r') as file:
                self.value_by_name = json.load(file)
        except FileNotFoundError:
            # If the file doesn't exist, create a default config
            self.value_by_name = {}

    def get_absolute_path(self, relative_path: str):
        return path.join(self.script_directory, relative_path)
    
    def save(self):
        with open(self.json_path, 'w') as file:
            json.dump(self.value_by_name, file, indent=4)

    # Define fields to represent configuration settings
    audio_path = property(lambda self: self.value_by_name.get("audio_path", "The Cruel Angel's Thesis.mp3"),
                             lambda self, value: self.value_by_name.update({"audio_path": value})) 
    
    video_output_path = property(lambda self: self.value_by_name.get("video_output_path", "Output.mp4"),
                             lambda self, value: self.value_by_name.update({"video_output_path": value})) 
    
    font_path = property(lambda self: self.value_by_name.get("font_path", "Font/NotoSans-Light.ttf"),
                             lambda self, value: self.value_by_name.update({"font_path": value})) 
    
    highlight_font_path = property(lambda self: self.value_by_name.get("highlight_font_path", "Font/NotoSans-Bold.ttf"),
                             lambda self, value: self.value_by_name.update({"highlight_font_path": value}))
    
    background_image_path = property(lambda self: self.value_by_name.get("background_image_path", r"Background\Gang.jpg"),
                             lambda self, value: self.value_by_name.update({"background_image_path": value})) 
    
    volume = property(lambda self: self.value_by_name.get("volume", 0.5),
                             lambda self, value: self.value_by_name.update({"volume": value})) 
    
    sound_enabled = property(lambda self: self.value_by_name.get("sound_enabled", True),
                            lambda self, value: self.value_by_name.update({"sound_enabled": value}))
    
    font_size = property(lambda self: self.value_by_name.get("font_size", 40),
                             lambda self, value: self.value_by_name.update({"font_size": value}))
    
    font_size_increment = property(lambda self: self.value_by_name.get("font_size_increment", 6),
                             lambda self, value: self.value_by_name.update({"font_size_increment": value}))
    
    window_width = property(lambda self: self.value_by_name.get("window_width", 1920),
                             lambda self, value: self.value_by_name.update({"window_width": value}))
    
    window_height = property(lambda self: self.value_by_name.get("window_height", 1080),
                             lambda self, value: self.value_by_name.update({"window_height": value}))   
    
    show_waveform = property(lambda self: self.value_by_name.get("show_waveform", False),
                             lambda self, value: self.value_by_name.update({"show_waveform": value})) 
      
    background_alpha = property(lambda self: self.value_by_name.get("background_alpha", 128),
                             lambda self, value: self.value_by_name.update({"background_alpha": value}))   
    
    # def create_property(self, name, default_value):
    # """ Doesnt work because then the fields then return a property object instead of the value. """
    #     return property(lambda self: self.value_by_name.get(name, default_value),
    #                     lambda self, value: self.value_by_name.update({name: value}))

    highlight_font_size = property(lambda self: self.font_size + self.font_size_increment)






