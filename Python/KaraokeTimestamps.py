import json
from Helper import *
from Japanese.BilingualVerse import *
from os.path import exists
from logging import *


class Tone:
    def __init__(self, start, end, verse_index, syllable_index, syllable):
        self.start = start
        self.end = end
        self.verse_index = verse_index
        self.syllable_index = syllable_index
        self.syllable = syllable

    def __str__(self) -> str:
        return (
            "Verse "
            + str(self.verse_index)
            + ": "
            + self.syllable
            + " ("
            + str2(self.start)
            + " - "
            + str2(self.end)
            + ")"
        )

    def __repr__(self) -> str:
        return str(self)


class KaraokeTimestamps:
    def __init__(self):
        self.tones: list[Tone] = []  # Use a list of Tone objects instead of pairs

        self.reset()

    @property
    def tone_count(self):
        return len(self.tones)

    def reset(self):
        self.last_start_timestamp = 0
        self.last_end_timestamp = 0

    def append(
        self,
        start_time: float,
        end_time: float,
        verse_index: int,
        syllable_index: int,
        syllable: str,
    ):
        """Add timestamps using time.time()."""

        # When mp3 is played completely, end_time may be negative
        if end_time < -1:
            end_time = start_time + 0.1

        if start_time <= end_time:
            # Create a new Tone object and add it to the list
            tone = Tone(start_time, end_time, verse_index, syllable_index, syllable)
            self.tones.append(tone)
        else:
            raise ValueError(
                "Invalid timestamp pair. Start time should be less than or equal to end time."
            )

    def save(self, file_name: str):
        """Exports timestamps to JSON with new lines after each pair."""
        data = {
            "tones": [
                {
                    "start": tone.start,
                    "end": tone.end,
                    "verse_index": tone.verse_index,
                    "syllable_index": tone.syllable_index,
                    "syllable": tone.syllable,
                }
                for tone in self.tones
            ]
        }
        with open(file_name, "w") as json_file:
            json.dump(data, json_file, indent=4)  # Set indent to format with 4 spaces
        info(f"Saved timestamps to {file_name}")

    def time_exceeds_start_timestamp(self, current_time):
        for tone in self.tones:
            if current_time > tone.start and tone.start > self.last_start_timestamp:
                self.last_start_timestamp = tone.start
                return True
        return False

    def time_exceeds_end_timestamp(self, current_time):
        for tone in self.tones:
            if current_time > tone.end and tone.end > self.last_end_timestamp:
                self.last_end_timestamp = tone.end
                return True
        return False

    def get_fill_portion(
        self, current_time: float, default: float
    ):  # , offset: float = 0):
        """Gets the portion which the tone of the current time is played."""
        for tone in self.tones:
            if tone.start <= current_time <= tone.end:
                fill = (current_time - tone.start) / (tone.end - tone.start)
                return clamp(fill, 0, 1)
        return default

    def get_tone_index_by_time(self, time) -> int:
        for index, tone in enumerate(self.tones):
            if time > tone.start:
                return index
        first_tone = self.tones[0]
        last_tone = self.tones[-1]
        if time <= first_tone.start:
            return 0
        elif time > last_tone.end:
            return len(self.tones) - 1
        else:
            raise ValueError("Invalid")

    def get_tone_where(self, bool_by_tone) -> Tone:
        """Finds the first tone which satisfies the given lambda."""
        for tone in self.tones:
            if bool_by_tone(tone):
                return tone

    def get_tones_where(self, bool_by_tone) -> list[Tone]:
        """Finds the first tone which satisfies the given lambda."""
        tones: list[Tone] = []
        for tone in self.tones:
            if bool_by_tone(tone):
                tones.append(tone)
        return tones

    def get_tone(self, time, index_offset) -> Tone:
        index = self.get_tone_index_by_time(time)
        return self.tones[index + index_offset]

    def improve(self, verses: list[BilingualVerse]):
        """Improves the timestamps by merging next and previous timestamps."""

        if len(self.tones) == 0:
            return

        # Parameters: From minimum 0 to maximum 1
        MergeEndWithNext = 0.3
        MergeStartWithPrevious = 0.3
        MergeEndWithNextInverse = 1 - MergeEndWithNext
        MergeStartWithPreviousInverse = 1 - MergeStartWithPrevious

        self.old_tones = list(self.tones)
        syllable_count = 0
        for verse in verses:
            syllable_count += verse.japanese_syllable_count
        if syllable_count != len(self.tones):
            info("There need to be exactly as much timestamps as syllables.")
            return
        total_index = 0
        for verse in verses:
            info("Verse:", verse.romaji)
            for index, syllable in enumerate(verse.japanese_syllables):
                if index < verse.japanese_syllable_count - 1:
                    tone = self.tones[total_index]
                    next_tone = self.tones[total_index + 1]
                    tone.end = (
                        MergeEndWithNextInverse * tone.end
                        + MergeEndWithNext * next_tone.start
                    )
                    next_tone.start = (
                        MergeStartWithPrevious * tone.end
                        + MergeStartWithPreviousInverse * next_tone.start
                    )
                    mean = (tone.end + next_tone.start) / 2
                    info(
                        syllable,
                        ":",
                        str2(tone.start),
                        ";",
                        str2(tone.end),
                        "=>",
                        str2(mean),
                        "(not the correct value)",
                    )
                total_index += 1

    @classmethod
    def load(cls, file_name: str):
        start_and_end_time_obj = cls()
        if not exists(file_name):
            return KaraokeTimestamps()
        with open(file_name, "r") as json_file:
            data = json.load(json_file)
            if "tones" in data:
                tones_data = data["tones"]
                # Create Tone objects from loaded data
                start_and_end_time_obj.tones = [
                    Tone(
                        tone_data["start"],
                        tone_data["end"],
                        tone_data["verse_index"],
                        tone_data["syllable_index"],
                        tone_data["syllable"],
                    )
                    for tone_data in tones_data
                ]
            else:
                raise ValueError("Invalid JSON data. Missing 'tones' key.")
        return start_and_end_time_obj
