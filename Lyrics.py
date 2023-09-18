from JapaneseWord import JapaneseWord


class Verse:

    def __init__(self, japanese, english, translations):
        self.japanese = japanese
        self.japanese = japanese
        self.english = english
        self.translations = translations

        splits = japanese.split(' ')
        self.words = [JapaneseWord(split) for split in splits]
        self.word_count = len(self.words)


class Translation:
    def __init__(self, japanese, english):
        self.japanese = japanese
        self.english = english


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
