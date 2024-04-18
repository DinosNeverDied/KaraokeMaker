import pygame
from pygame.locals import *
import os
from os import path
from Gui.Button import Button
from Config import Config
from PygameHelper import bring_pygame_window_to_foreground
from Japanese.VerseState import VerseState
from Gui.Waveform import Waveform
from VerseDisplay import *
from Helper import *
from pygame.font import Font
from AudioHelper import *
from KaraokeTimestamps import *
from logging import *
from pathlib import Path

music = pygame.mixer.music


class KaraokerMaker:

    def __init__(self):

        Stopwatch.Start()

        # Setup pygame
        pygame.init()
        pygame.mixer.init()
        pygame.display.set_caption("Karaoke Maker")
        pygame.display.set_icon(pygame.image.load("ChannelIcon/Karaoke-32x32.png"))
        self.clock = pygame.time.Clock()

        # Get the root directory and config
        script_directory = os.path.dirname(os.path.abspath(__file__))
        self.root_directory = Path(script_directory).parent.absolute()

        self.config_path = path.join(self.root_directory, "config.json")
        self.config = Config(self.config_path)
        self.project_directory = path.join(
            self.root_directory, "VideoProduction", self.config.current_project_folder
        )

        self.keys_down = []

        Stopwatch.Info("INFOTIME: started")

        # Load verses
        self.verses = load_verses_from_json(
            path.join(self.project_directory, "Verses.json"), False, self.config
        )

        Stopwatch.Info("INFOTIME: loaded verses")

        self.last_tone = None
        self.is_f_key_down = False
        """ Keeping f pressed will advance through syllable in high tempo. """
        """ The current time in the audio file in seconds. """
        self.highlighted_translation = None
        self.buttons: list[Button] = []

        self.audio_start_time = 0

        # Setup filewatcher
        self.config_change_timestamp = os.stat(self.config_path).st_mtime
        self.shall_check_for_config_change = True

        # Reset origin state
        self.reset()

        Stopwatch.Info("INFOTIME: resetted")

        # Start pygame loop
        self.running = True
        while self.running:
            self.handle_events()
            self.update()
            self.draw()
            pygame.display.update()
            self.clock.tick(30)  # Adjust the fps for playback speed

    @property
    def previous_verse_display(self):
        return (
            self.displays[self.verse_index - 1] if self.verse_index - 1 >= 0 else None
        )

    @property
    def verse_display(self):
        return (
            self.displays[self.verse_index]
            if self.verse_index < len(self.displays)
            else None
        )

    @property
    def next_verse_display(self):
        return (
            self.displays[self.verse_index + 1]
            if self.verse_index + 1 < len(self.displays)
            else None
        )

    @property
    def display_to_blend_in(self):
        return (
            self.displays[self.verse_index_to_blend_in]
            if self.verse_index_to_blend_in < len(self.displays)
            else None
        )

    @property
    def in_replay_mode(self):
        return self.config.in_replay_mode

    @property
    def in_record_mode(self):
        return not self.config.in_replay_mode

    @in_replay_mode.setter
    def in_replay_mode(self, value):
        self.config.in_replay_mode = value

    def reset(self, reload_config=True):
        """Initializes or resets almost anything. Needed for the "restart" button."""
        # Load config
        if reload_config:
            self.config = Config(self.config_path)
            info(f"Reloaded config with replay mode = {self.config.in_replay_mode}")

        # Get the paths
        audio_path = path.join(self.project_directory, "Audio.mp3")
        self.timestamp_path = path.join(self.project_directory, "Timestamps.json")

        if self.config.audio_speed != 1:
            audio_path = return_mp3_with_changed_tempo(
                audio_path, self.config.audio_speed
            )

        self.set_size_and_background()

        # Initialize audio
        self.audio_start_time = 0

        # Load audio
        music.load(audio_path)
        self.audio_length = pygame.mixer.Sound(audio_path).get_length()
        if self.config.sound_enabled:
            music.play()
        self.update_volume()
        self.forward_or_rewind_music(self.config.audio_starting_time)

        # Setup waveform
        if self.config.waveform_enabled:
            self.waveform = Waveform(self.screen, self.config, audio_path, 5)

        self.verse_index = 0
        self.verse_index_to_blend_in = 1

        # Load or create timestamps
        if self.in_replay_mode:
            self.timestamps = KaraokeTimestamps.load(
                get_absolute_path(self.timestamp_path)
            )
            if self.timestamps.tone_count == 0:
                self.config.in_replay_mode = False
                self.config.save()
            else:
                self.timestamps.improve(self.verses)
        else:
            self.timestamps = KaraokeTimestamps()

        # Create verse displays
        self.displays: list[VerseDisplay] = []
        for index, verse in enumerate(self.verses):
            if index < self.config.starting_verse_index:
                continue

            display = VerseDisplay(
                self.screen,
                self.config,
                verse,
                index,
                "Verse" + str(index),
                self.timestamps,
            )
            display.offset = (
                0,
                (
                    self.config.window_height
                    - self.config.text_distance_from_border
                    - display.get_total_height()  # Bottom
                    if index % 2 == 0
                    else self.config.text_distance_from_border
                ),
            )  # Top
            # To do: set pos in config
            display.visible = False
            self.displays.append(display)
        self.displays[0].visible = True

        # Reset buttons
        self.buttons.clear()
        if self.config.show_buttons:
            button_font = Font(self.config.font_path, 16)
            button_width = 140
            x = 0

            def add_button(text, on_click) -> Button:
                nonlocal x
                button = Button(
                    text,
                    button_font,
                    on_click,
                    position=(x, 0),
                    size=(button_width, 30),
                )
                self.buttons.append(button)
                x += button_width + 10

                button.visible = self.config.show_ui

                return button

            self.button_restart = add_button("Restart", self.reset)
            self.button_config = add_button(
                "Open config", lambda: os.startfile(self.config_path)
            )
            self.button_play = add_button("Pause", self.play_or_pause)
            self.button_mute = add_button(
                "Mute" if self.config.sound_enabled else "Unmute", self.mute_or_unmute
            )
            self.button_mode = add_button(
                (
                    "Go to record mode"
                    if self.config.in_replay_mode
                    else "Go to replay mode"
                ),
                self.change_play_record_mode,
            )
            self.button_save_timestamps = add_button(
                "Save timestamps",
                lambda: self.save_timestamps(),
            )
            self.button_speed = add_button("Speed (1x)", self.change_speed)
            self.button_speed = add_button(
                "Show ui (rightclick)", self.change_ui_visibility
            )

        bring_pygame_window_to_foreground()

    def save_timestamps(self):
        self.timestamps.save(self.timestamp_path)

    def play_or_pause(self):
        if self.button_play.text == "Play":
            music.unpause()
            self.button_play.text = "Pause"
        else:
            music.pause()
            self.button_play.text = "Play"

    def change_play_record_mode(self):
        self.shall_check_for_config_change = False

        if self.config.in_replay_mode:
            self.config.in_replay_mode = False
            self.button_mode.text = "Go to replay mode"
        else:
            self.config.in_replay_mode = True
            self.button_mode.text = "Go to record mode"

        self.config.save()
        self.reset()

        self.shall_check_for_config_change = True

    def mute_or_unmute(self):
        if self.button_mute.text == "Unmute":
            # Start playing if not started yet
            if music.get_pos() == -1:
                music.play()
            self.config.sound_enabled = True
            self.button_mute.text = "Mute"
        else:
            self.config.sound_enabled = False
            self.button_mute.text = "Unmute"
        self.config.save()
        self.update_volume()

    def change_speed(self):
        if self.button_speed == "Speed (1x)":
            self.button_speed = "Speed (2x)"
            self.config.audio_speed = 2
        else:
            self.button_speed = "Speed (1x)"
            self.config.audio_speed = 1
        self.config.save()

    def change_ui_visibility(self):
        self.config.show_ui = not self.config.show_ui

        self.config.save()
        self.reset()

    def set_size_and_background(self):
        """Set the size of the applciation and the background."""
        self.window_size = (self.config.window_width, self.config.window_height)
        self.screen = pygame.display.set_mode(
            self.window_size
        )  # Set the window dimensions
        image_path = path.join(self.project_directory, "Background.png")
        if not os.path.exists(image_path):
            image_path = path.join(self.project_directory, "Background.jpg")
        self.background_image = pygame.transform.scale(
            pygame.image.load(image_path), self.window_size
        )
        self.background_image.set_alpha(self.config.background_alpha)

    def update_volume(self):
        """Updates the pygame sound volume with the config sound settings."""
        music.set_volume(self.config.audio_volume if self.config.sound_enabled else 0)

    def check_for_config_change(self):
        """Checks if the change timestamp of the config.json changed, e.g. when self.config.save() was called."""
        stamp = os.stat(self.config_path).st_mtime
        if self.shall_check_for_config_change and stamp != self.config_change_timestamp:
            self.config_change_timestamp = stamp

            info("Config changed. Reloading config.")
            self.reload_config()

    def reload_config(self):
        """Reloads the config from the path and applies it (soft reset)."""
        self.config = Config(self.config_path)
        self.set_size_and_background()
        for display in self.displays:
            display.update_config(self.config)
        music.set_volume(self.config.audio_volume if self.config.sound_enabled else 0)

    @property
    def audio_time(self):
        return self.audio_start_time + self.seconds_since_music_playing

    def update(self):
        """All logic before drawing here"""
        pygame.display.set_caption(f"Karaoke Maker {str3(self.audio_time)}")

        if self.in_replay_mode:
            time = (
                self.audio_time + self.config.replay_delay
            ) * self.config.audio_speed
            if self.timestamps.time_exceeds_start_timestamp(time):
                self.advance_syllable()
            if self.timestamps.time_exceeds_end_timestamp(time):
                self.unhighlight_syllable()

        self.check_for_config_change()

        self.may_blend_verse_in()

        if self.previous_verse_display:
            self.previous_verse_display.update(self.audio_time)
        if self.verse_display:
            self.verse_display.update(self.audio_time)
        if self.next_verse_display:
            self.next_verse_display.update(self.audio_time)

        if self.is_f_key_down and self.in_record_mode:
            self.advance_syllable()
            self.unhighlight_syllable()

    def draw(self):
        """All drawing here."""
        # Reset the screen to black
        self.screen.fill(Black)

        # Draw background
        self.screen.blit(
            self.background_image, (0, 0)
        )  # Use (0, 0) to position it at the top-left corner

        # Draw buttons
        for button in self.buttons:
            button.draw(self.screen)

        # Draw the waveform
        if self.config.waveform_enabled:
            self.waveform.draw(self.audio_time)
            self.waveform.draw_on_parent(
                (0, self.config.window_height - self.waveform.height)
            )

        # Draw verses
        if self.previous_verse_display and self.previous_verse_display.visible:
            self.previous_verse_display.draw()
        if self.verse_display:
            self.verse_display.draw_if_requested()
        if self.next_verse_display:
            self.next_verse_display.draw_if_requested()

        # Draw verses on parent
        if self.previous_verse_display:
            self.previous_verse_display.draw_on_parent()
        if self.verse_display:
            self.verse_display.draw_on_parent()
        if self.next_verse_display:
            self.next_verse_display.draw_on_parent()

    def handle_events(self):
        """Handle events/input."""
        for event in pygame.event.get():
            if event.type == QUIT:
                self.running = False
            elif event.type in [MOUSEBUTTONDOWN, MOUSEBUTTONUP]:
                self.process_mouse_input(event.button, event.type, event.pos)
            elif event.type in [KEYDOWN, KEYUP]:
                self.process_key_input(event.key, event.type)

    def process_mouse_input(self, button, type, position):
        # Mouse down
        if type == MOUSEBUTTONDOWN:
            if button == 1:  # Leftclick
                # Check if button was clicked and return
                for button in self.buttons:
                    if button.check_click(position):
                        return

                if self.in_record_mode:
                    # Clicking highlights syllable..
                    self.advance_syllable()
                else:
                    # .. or it toggles pause
                    self.play_or_pause()

            elif button == 2:
                # Middle mouse click resets
                self.reset()

            elif button == 3:
                # Rightclick hides ui
                self.change_ui_visibility()

            # elif button == 4: # Mouse scroll up
            elif button == 5:
                # Mouse scroll down
                if self.in_record_mode:
                    self.advance_syllable()
        # Mouse up
        elif type == MOUSEBUTTONUP:
            if button == 1:  # Leftclick up
                # Return when button was clicked
                for button in self.buttons:
                    if button.check_collission(position):
                        return
                if self.in_record_mode:
                    self.unhighlight_syllable()

    @property
    def seconds_since_music_playing(self):
        return 0.001 * music.get_pos()

    def forward_or_rewind_music(self, delta_seconds):
        """Jumps the given time delta in the music."""
        # All times are given in seconds
        old_position = self.audio_time
        new_position = max(0, old_position + delta_seconds)
        music.rewind()
        music.play(0, new_position)
        self.audio_start_time = new_position
        info(f"Jumped in music from {old_position} to {new_position}")

        # music.rewind()

    def process_key_input(self, key, type):
        # Key down
        if type == KEYDOWN:
            self.keys_down.append(key)
            if key == K_r:
                # R = Record mode will be enabled
                self.config.in_replay_mode = True
                self.config.show_buttons = False
                self.shall_check_for_config_change = False
                self.config.save()
                self.shall_check_for_config_change = True
                self.reset()
            if key == K_ESCAPE:
                # Escape = Close application
                self.running = False
            if key == K_SPACE:
                self.play_or_pause()
            if key in [K_y, K_x]:
                # if K_y not in self.keys_down and K_x not in self.keys_down:
                # X or y will advance the syllable
                if self.in_record_mode:
                    if self.verse_display.is_syllable_highlighted:
                        self.unhighlight_syllable()
                    self.advance_syllable()
            if key == K_LEFT:
                self.forward_or_rewind_music(-2)
            if key == K_RIGHT:
                self.forward_or_rewind_music(2)

            if key == K_r:
                self.reset()

            if key == K_s:
                self.save_timestamps()

            if key == K_f:
                self.is_f_key_down = True
            #     if self.in_record_mode:
            #         current_display = self.current_display
            #         while current_display == self.current_display and self.current_display.remaining_verse_syllable_count > 1:
            #             self.highlight_syllable()
            #             if self.current_display:
            #                 self.unhighlight_syllable()
        # Key up
        if type == KEYUP:
            self.keys_down.remove(key)
            if key in [K_y, K_x]:
                if self.in_record_mode:
                    self.unhighlight_syllable()
            if key == K_f:
                self.is_f_key_down = False

    def advance_syllable(self):
        """Highlights the next syllable."""

        if not self.verse_display:
            return

        if self.verse_display.is_syllable_highlighted:
            info("Syllable is highlighted already. Unhighlighting.")
            self.unhighlight_syllable()

        if self.verse_display.state == VerseState.End_Of_Verse:
            self.advance_verse()

        self.last_highlight_time = self.audio_time

        self.verse_display.advance_syllable()

        if self.config.waveform_enabled:
            self.waveform.marker_times.append(self.audio_time)

    def unhighlight_syllable(self):
        """Unhighlights the current syllable."""

        if not self.verse_display:
            return

        # Append timestamp in record mode
        if not self.config.in_replay_mode:
            self.timestamps.append(
                self.last_highlight_time,
                self.audio_time,
                self.verse_display.verse_index,
                self.verse_display.syllable_index,
                self.verse_display.current_japanese_syllable,
            )

        self.verse_display.finish_syllable()

        info(f"State: {self.verse_display.state}")
        # When reached end of verse, blend out current verse and set visible next verse
        if self.verse_display.state == VerseState.End_Of_Verse:
            self.advance_verse()

    def advance_verse(self):
        """Blends out the current verse and increments the verse index."""
        self.verse_display.blend_out(self.verse_display.verse.longer_fade_out_seconds)

        self.verse_index += 1

        if self.verse_display:
            info(
                f"\nCurrent VerseDisplay: {self.verse_display.verse} (index={self.verse_index})"
            )

    def may_blend_verse_in(self):
        """May blends in the next verse display."""

        # Make next display visible if its verse starts soon
        if self.display_to_blend_in:
            if self.in_replay_mode:
                # Replay mode: Advance short time before next verse starts
                tone = self.timestamps.get_tone_where(
                    lambda tone: tone.verse_index
                    == self.display_to_blend_in.verse_index
                )
                if tone:
                    if tone != self.last_tone:
                        info(f"Next start: {tone}")
                        self.last_tone = tone
                    time_to_next_verse = tone.start - self.audio_time
                    # info("time to next verse:", time_to_next_verse)x
                    if time_to_next_verse < self.config.fade_in_time:
                        print_blending(
                            "Blending in: " + str(self.next_verse_display.verse)
                        )
                        self.display_to_blend_in.blend_in()
                        self.verse_index_to_blend_in += 1
            else:
                # Record mode: Advance at third last syllable
                if (
                    self.verse_display
                    and self.verse_display.remaining_verse_syllable_count <= 3
                    and self.next_verse_display
                ):
                    if not self.next_verse_display.visible:
                        print_blending(
                            "Blending in: " + str(self.next_verse_display.verse)
                        )
                        self.next_verse_display.blend_in()


def print_blending(text):
    if False:
        info(text)
