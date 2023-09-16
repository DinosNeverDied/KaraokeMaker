from pygame.locals import *
import sys
from moviepy.editor import *
from moviepy.video.VideoClip import TextClip
from moviepy.editor import VideoFileClip

from KaraokerMakerGui import KaraokerMakerGui

import kysplitter

# Constants
Black_Video_Path = r"E:\Coding\KaraokeMaker\Black.mp4"
Audio_Path = r"E:\Coding\KaraokeMaker\The Cruel Angel's Thesis.mp3"
Video_Output_Path = r"E:\Coding\KaraokeMaker\Output.mp4"

Lyrics = """Zankoku na tenshi no you ni
Shonen yo, shinwa ni nare...

Aoi kaze ga ima mune no doa wo tataitemo,
Watashi dake wo tada mitsumete
Hohoenderu Anata
Sotto Fureru mono
Motomeru koto ni muchuu de,
Unmei sae mada shiranai itaikena hitom

Dakedo itsuka kizuku deshou
Sono senaka ni wa
Haruka mirai mezasu tame no
Hane ga aru koto...

Zankoku na tenshi no te-ze
Madobe kara yagate tobitatsu
Hotobashiru atsui patosu de
Omoide wo uragiru nara
O-zora wo daite kagayaku
Shonen yo, shinwa ni nare

Zutto nemutteru watashi no ai no yurikago
Anata dake ga yume no shisha ni
Yobareru asa ga kuru
Hosoi kubisuji wo tsukiakari ga utsushiteru
Sekai-ju- no toki wo tomete
Tojikometai kedo...

Moshi mo futari aeta koto ni imi ga aru nara,
Watashi wa, sou, jiyu- wo shiru
Tame no Baiburu

Zankoku na tenshi no te-ze
Kanashimi ga soshite hajimaru
Dakishimeta inochi no katachi
Sono yume ni mezameta toki2
Dare yori mo hikari wo hanatsu
Shonen yo, shinwa ni nare

Hito wa ai wo tsumugi nagara rekishi wo tsukuru
Megami nante narenai mama
Watashi wa ikiru...

Zankoku na tenshi no te-ze
Madobe kara yagate tobitatsu
Hotobashiru atsui patosu de
Omoide wo uragiru nara
O-zora wo daite kagayaku
Shonen yo, shinwa ni nare"""
# Lyrics = "Deshou hindo shinwa sotto you noo tatai" # For testing 


def create_black_video(output_path, length_seconds):
    """ Create a black video of the given length in seconds """

    # Create a single frame with text
    txt = TextClip("Hello, World!", fontsize=70, color='black', bg_color='black')

    # Generate a video with a single frame
    video = txt.set_duration(length_seconds)  # in seconds

    # Write the video to a file
    video.write_videofile(output_path, codec='libx264', fps=30)

# create_black_video(Black_Video_Path, 30)




class LyricsChunk:

    def __init__(self, lyrics, duration):
        self.lyrics = lyrics
        self.duration = duration


def create_lyrics_video(output_path, lyricsChunks: list[LyricsChunk]):
    # Initialize a list to hold text clips
    text_clips = []
    audio = AudioFileClip(Audio_Path)

    for chunk in lyricsChunks:
        # Create a text clip for each lyric
        text_clip = TextClip(chunk.lyrics, fontsize=70,
                             color='white', bg_color='black')
        text_clip = text_clip.set_duration(chunk.duration)
        text_clips.append(text_clip)

    # Concatenate the text clips to create the final video
    final_video = concatenate_videoclips(text_clips, method="compose")

    # Export the final video
    final_video.set_audio(audio).write_videofile(
        output_path, fps=30, codec='libx264')


gui = KaraokerMakerGui(Lyrics)
