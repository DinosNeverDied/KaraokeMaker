from Gui.SurfaceObject import *
from Gui.SyllableRequest import *
from Japanese.VerseState import *
from pygame.rect import Rect
from Config import *
from Helper import *
from Japanese.BilingualVerse import *
from pygame.font import Font
import pygame
from pygame import *
from Japanese.EnglishJapaneseTranslation import *
from Gui.WhitespaceRequest import *
from TextDisplay import *
from PygameHelper import *
from KaraokeTimestamps import *
from logging import *


class VerseDisplay(SurfaceObject):
    """Displays a verse in Japanese and in English at once. Colorizes the words when the music progresses."""

    def __init__(
        self,
        screen,
        config: Config,
        verse: BilingualVerse,
        verse_index: int,
        name: str,
        timestamps: KaraokeTimestamps = None,
    ):
        super().__init__(screen, config.window_width, 0.4 * config.window_height, name)

        self.is_syllable_highlighted = False
        """ This bool is true after advance_syllable was called but finish_syllable was not called yet. """

        self.config: Config = config

        self.verse: BilingualVerse = verse
        self.timestamps: KaraokeTimestamps = timestamps

        self.default_font = pygame.font.Font(
            self.config.font_path, 50
        )  # Arbitrary starting font size
        self.default_font_size = self.default_font.get_height()

        self.verse_index = verse_index  # -1 means no verse visible
        """ The index of this verse in the whole song. """

        self.syllable_index = -1  # -1 means no syllable is highlighted
        """ The index of the current syllable. Means japanese syllable by default. If japanese syllables are missing, english must be used. """

        self.japanese_width = 0
        self.english_width = 0

        self.highlighted_japanese_displays: set[TextDisplay] = set()
        self.highlighted_translation = None
        """ The currently highlighted translation. This variable is set in draw_japanese_words(). """

        self.fill_portion = 0
        """ Fill portion of current japanese syllable. """

        self.fill_portion_starting_dash = 0
        """ Fill portion of the dash at verse start. """
        self.highlighted_request_by_index = {}

        self.setup()
        self.request_draw()

    def get_fitting_translation(self, english_word_index) -> EnglishJapaneseTranslation:
        """Gets the translation in the verse where the english word index matches."""
        for translation in self.verse.translations:
            if not translation.english_word_indices:
                warn("ENGLISH WORD INDICES ARE MISSING.")
            if (
                english_word_index in translation.english_word_indices
                and translation.japanese_syllable_indices[0] <= self.syllable_index
            ):
                return translation
        else:
            return None

    def blend_in(self, time_offset=0, callback=None):
        info(f"Blending in: {self.verse}")
        self.start_blending(0, 350, self.config.fade_in_time + time_offset, callback)

    def blend_out(self, time_offset=0):
        info(f"Blending out: {self.verse}")
        self.start_blending(350, 0, self.config.fade_out_time + time_offset)

    @property
    def max_width_using_default_font(self):
        """Estimate width of current verse with default font."""
        total_space_distance_japanese = (
            self.verse.japanese_word_count
            * self.config.space_distance_japanese_multiplier
            * self.default_font_size
        )
        total_space_distance_english = (
            self.verse.english_word_count
            * self.config.space_distance_english_multiplier
            * self.default_font_size
        )
        romaji_width = (
            measure_text(self.verse.romaji, self.default_font).width
            + total_space_distance_japanese
        )
        english_width = (
            measure_text(self.verse.english, self.default_font).width
            + total_space_distance_english
        )
        return max(romaji_width, english_width)

    @property
    def state(self) -> VerseState:
        """Gets the current state in the verse (in dependancy of syllable index and available words)."""
        if self.syllable_index == -1:
            return VerseState.Start_Of_Verse
        elif (
            self.syllable_index == self.dependant_syllable_count - 1
            and not self.is_syllable_highlighted
        ):
            return VerseState.End_Of_Verse
        elif self.syllable_index < self.dependant_syllable_count:

            if self.japanese_is_missing:
                return VerseState.Between_Words

            # Go through syllables and shorten the current word by each syllable
            word_index = 0
            remaining_word = self.verse.japanese_words[word_index]
            for index, syllable in enumerate(self.verse.japanese_syllables):
                assert remaining_word.startswith(syllable)
                remaining_word = remaining_word.removeprefix(syllable)

                if index == self.syllable_index:
                    break

                # If current word is empty, go to next word
                if remaining_word == "":
                    word_index += 1
                    remaining_word = self.verse.japanese_words[word_index]

            if remaining_word == "":
                return VerseState.Between_Words

            return VerseState.Within_Word
        else:
            info("Verse state is invalid!")
            return VerseState.Invalid

    @property
    def remaining_verse_syllable_count(self):
        """Gets the count of remaining syllables in the current verse."""
        return self.verse.japanese_syllable_count - self.syllable_index

    @property
    def japanese_syllable_count(self):
        """Gets the count of syllables in the current verse."""
        return self.verse.japanese_syllable_count

    @property
    def current_japanese_syllable(self):
        if self.syllable_index >= self.verse.japanese_syllable_count:
            info("No current japanese syllable available")
            return ""

        return self.verse.japanese_syllables[self.syllable_index]

    def reset(self):
        """Go to start of verse."""
        self.syllable_index = 0

    def update_config(self, config):
        self.config = config
        self.setup()
        self.request_draw()

    def setup(self):
        """Sets up all configuration (scaling, spacing) for the current verse."""
        info("Setting up verse display")

        # Calculate scaling factor (to fill the screen nicely) and font sizes
        scale = (
            self.config.lyrics_screen_width
            * self.config.window_width
            / self.max_width_using_default_font
        )

        # Japanese font size
        self.font_size_japanese = min(
            self.config.max_unhighlighted_font_size, int(scale * 50)
        )

        # English font size
        self.font_size_english = int(
            self.font_size_japanese * self.config.font_size_english_multiplier
        )

        # Create fonts
        self.font_japanese = Font(self.config.font_path, self.font_size_japanese)
        self.font_english = Font(self.config.font_path, self.font_size_english)
        self.highlight_font_japanese = Font(
            self.config.highlight_font_path,
            int(self.font_size_japanese * self.config.font_size_highlight_multiplier),
        )
        self.highlight_font_english = Font(
            self.config.highlight_font_path,
            int(self.font_size_english * self.config.font_size_highlight_multiplier),
        )

        self.space_distance_romaji = (
            self.config.space_distance_japanese_multiplier * self.font_size_japanese
        )
        """ The distance (in pixels?) between to TextDisplays in this verse. """
        self.space_distance_english = (
            self.config.space_distance_english_multiplier * self.font_size_japanese
        )
        """ The distance (in pixels?) between to TextDisplays in this verse. """

        # Collect syllable requests
        self.requests = []

        # Add - in replay mode
        if self.config.in_replay_mode:
            self.requests.append(VerseStartRequest())

        for translation in self.verse.translations:
            for syllable_list in translation.syllable_lists:
                # Add syllables
                for syllable in syllable_list:
                    self.requests.append(SyllableRequest(syllable, translation))
                # Add whitespace
                self.requests.append(WhitespaceRequest())

        # Create variable for syllables requests only
        self.syllable_requests = [
            it for it in self.requests if isinstance(it, SyllableRequest)
        ]

        self.create_japanese_text_displays()
        self.create_english_text_displays()

        # info("Widths: japanese =:", str0(self.japanese_width), "| english =", str0(self.english_width))

    def create_japanese_text_displays(self):
        """Measure total japanese width and create text displays"""
        self.japanese_text_displays: list[TextDisplay] = []
        self.japanese_width = 0
        for request in self.requests:
            if isinstance(request, VerseStartRequest):
                self.verse_start_display = TextDisplay(
                    self.surface,
                    self.config,
                    self.config.verse_starting_sign,
                    Transparent,
                    self.font_japanese,
                    self.highlight_font_japanese,
                )
                self.verse_start_display.offset = (self.japanese_width, 0)
                # self.japanese_text_displays.append(display)
                self.japanese_width += (
                    self.space_distance_romaji + self.verse_start_display.width
                )
            elif isinstance(request, SyllableRequest):
                # Create and add display
                display = TextDisplay(
                    self.surface,
                    self.config,
                    request.syllable,
                    request.translation.color,
                    self.font_japanese,
                    self.highlight_font_japanese,
                )
                display.offset = (self.japanese_width, 0)
                self.japanese_text_displays.append(display)
                # Increment width
                self.japanese_width += self.space_distance_romaji + display.width
            elif isinstance(request, WhitespaceRequest):
                # Increment width
                self.japanese_width += self.space_distance_romaji

    def create_english_text_displays(self):
        """Measure total english width and create text displays"""
        self.english_text_displays = []
        self.english_width = 0
        y = self.config.distance_between_lines_multiplier * self.font_size_japanese
        for word in self.verse.english_words:
            # Create translation, create and add word display
            translation = next(
                (it for it in self.verse.translations if it.english == word), None
            )
            display = TextDisplay(
                self.surface,
                self.config,
                word,
                translation.color if translation else self.config.default_handled_color,
                self.font_english,
                self.highlight_font_english,
            )
            display.offset = (self.english_width, y)
            self.english_text_displays.append(display)
            # Increment width
            self.english_width += self.space_distance_english + display.width

    def get_total_height(self):
        """Gets the total height in pixels of the two fonts and the space inbetween."""
        return self.font_size_japanese * (
            1 + self.config.distance_between_lines_multiplier
        )

    @property
    def japanese_is_missing(self):
        return self.verse.japanese_word_count <= 0

    @property
    def syllable_index_exceeded_count(self):
        """Checks if the syllable index is at least as big as the word count. Japanese or (if missing) english word count can be used."""
        return self.syllable_index >= self.dependant_syllable_count

    @property
    def dependant_syllable_count(self):
        """Gets the count of syllables in the current verse."""
        return (
            self.verse.english_word_count
            if self.japanese_is_missing
            else self.verse.japanese_syllable_count
        )

    def advance_syllable(self) -> bool:
        """Goes to the next syllable or word. Returns true when end is reached."""

        if self.syllable_index_exceeded_count:
            info("Verse is already finished")
            return

        if self.is_syllable_highlighted:
            info(
                f"Syllable {self.current_japanese_syllable} is highlighted already. Quitting."
            )
            # self.finish_syllable()
            return

        # Increment syllable
        self.syllable_index += 1

        self.fill_portion = 0
        self.is_syllable_highlighted = True
        self.request_draw()

        info(f"Highlighting syllable: {self.current_japanese_syllable}")

    def finish_syllable(self):
        """Unhighlights the current syllable if unhighlighting is enabled."""

        self.is_syllable_highlighted = False
        self.highlighted_translation = None

        self.request_draw()

        info(f"Finishing syllable: {self.current_japanese_syllable}")

    def draw(self):
        """Resets the surface and draws japanese and english lyrics to it."""

        if not self.drawing_enabled:
            return

        self.surface.fill(Transparent)

        self.draw_japanese_words()
        self.draw_english_words()

    @property
    def drawing_enabled(self):
        return self.verse and self.visible

    def draw_japanese_words(self):
        """Creates syllables requests and uses them later to draw the syllables."""

        if not self.drawing_enabled:
            return

        center_x = self.half_width - self.japanese_width / 2

        # Iterate all syllable requests
        syllable_index = 0
        highlighted_request = None
        for request in self.requests:

            # Draw - at verse start
            if (
                isinstance(request, VerseStartRequest)
                and len(self.japanese_text_displays) > 0
            ):
                color = self.japanese_text_displays[0].filled_color

                self.verse_start_display.draw_text(
                    False,
                    color,
                    self.config.default_unhandled_color,
                    self.fill_portion_starting_dash,
                )
                self.verse_start_display.draw_on_parent((center_x, 0))

            # Draw syllable
            elif isinstance(request, SyllableRequest):

                # Check if highlighted
                if syllable_index == self.syllable_index:
                    highlighted_request = self.syllable_requests[syllable_index]

                # Get highlighted flag and fill portion
                is_highlighted = (
                    self.is_syllable_highlighted and request == highlighted_request
                )
                if is_highlighted and self.config.in_replay_mode:
                    # Fill portion is between 0 and 1
                    fill_portion = self.fill_portion
                else:
                    # Fill portion is 0 or 1 based on current index
                    fill_portion = 1 if syllable_index <= self.syllable_index else 0

                # Get display and draw
                display: TextDisplay = self.japanese_text_displays[syllable_index]
                display.draw_text(
                    is_highlighted,
                    request.translation.color,
                    self.config.default_unhandled_color,
                    fill_portion,
                )
                display.draw_on_parent((center_x, 0))

                if is_highlighted:
                    self.highlighted_japanese_displays.add(display)

                syllable_index += 1

        self.highlighted_translation = (
            highlighted_request.translation
            if highlighted_request
            else self.highlighted_translation
        )

    def update(self, audio_time):
        super().update()

        # Update fill portion in replay mode on each update
        if self.config.in_replay_mode:

            # Get tones which is in the associated verse
            tones_in_verse = self.timestamps.get_tones_where(
                lambda tone: tone.verse_index == self.verse_index
            )

            verse_start_time = tones_in_verse[0].start
            verse_end_time = tones_in_verse[-1].end

            timeUntilVerseStarts = audio_time - verse_start_time
            dash_fill_time = 0.75 * self.config.fade_in_time
            if -dash_fill_time < timeUntilVerseStarts:
                # Set fill portion for starting dash
                self.fill_portion_starting_dash = get_value_on_linear_function_clamped(
                    timeUntilVerseStarts, (-dash_fill_time, 0), (0, 1), 0, 1
                )
                # info(
                #     f"{str2(timeUntilVerseStarts)}: {str2(self.fill_portion_starting_dash)}"
                # )
                self.request_draw()

            if audio_time < verse_start_time:
                fill_portion = 0
            elif audio_time > verse_end_time:
                fill_portion = 1
            else:
                # Request redraw if fill portion changes
                fill_portion = self.timestamps.get_fill_portion(
                    audio_time, 1 if self.fill_portion > 0 else 0
                )

            if self.fill_portion != fill_portion:
                self.fill_portion = fill_portion
                self.request_draw()
                # info("Fill:", str2(self.fill))

    def draw_english_words(self):
        """Draw all english words."""

        center_x = self.half_width - self.english_width / 2

        # Iterate all english words indices and draw the word (word variable is used for debugging)
        for index, word in enumerate(self.verse.english_words):
            fill_portion = 0

            isHighlighted = False

            if self.japanese_is_missing:
                translation = None
                is_index_highlighted = index == self.syllable_index
            else:
                translation = self.get_fitting_translation(index)

                is_index_highlighted = (
                    self.highlighted_translation is not None
                    and self.highlighted_translation == translation
                )

                # use Japanese in order to determine highlighting
                if translation:
                    firstIndex = translation.japanese_syllable_indices[0]
                    lastIndex = translation.japanese_syllable_indices[-1]

                    # Is or was the japanese translation to this english word already highlighted?
                    japaneseWasHighlighted = firstIndex <= self.syllable_index
                    isHighlighted = firstIndex <= self.syllable_index < lastIndex

                    if japaneseWasHighlighted:
                        fill_portion = 1

            # Draw english word
            display: TextDisplay = self.english_text_displays[index]
            filled_color = (
                translation.color if translation else self.config.default_handled_color
            )

            # When japanese is missing, the fill portion specifies the length of the english words.
            # So we can use fill portion here.
            if self.japanese_is_missing:
                englishWasHighlighted = self.syllable_index >= index
                isHighlighted = self.syllable_index == index

                if isHighlighted:
                    fill_portion = self.fill_portion
                elif englishWasHighlighted:
                    fill_portion = 1

            # if not translation:
            #     print(f"Missing translation for {self.verse.english_words[index]}")
            display.draw_text(
                isHighlighted
                or (self.is_syllable_highlighted and is_index_highlighted),
                filled_color,
                self.config.default_unhandled_color,
                fill_portion,
            )
            display.draw_on_parent((center_x, 0))

    def __repr__(self):
        return f"VerseDisplay {self.verse_index}: {self.verse}"
