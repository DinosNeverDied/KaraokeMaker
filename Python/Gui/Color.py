class Colors:
    """List of all valid translation colors. Defined as (R, G, B) tuples."""

    Green = (50, 220, 50)
    Orange = (220, 140, 20)
    Red = (240, 40, 40)
    Pink = (240, 170, 170)
    Blue = (30, 140, 220)
    Yellow = (220, 220, 30)
    Purple = (230, 30, 230)
    Cyan = (30, 220, 220)
    DarkPurple = (150, 30, 150)
    DarkBlue = (60, 70, 210)
    DarkRed = (190, 60, 60)
    DarkOrange = (180, 30, 10)
    DarkGreen = (20, 160, 120)
    LightBlue = (130, 180, 250)
    Brown = (150, 110, 70)
    Gray = (130, 130, 130)

    @staticmethod
    def getColorsDict():
        """Gets color names and their RGB values as a dictionary."""

        color_data = {}
        for attr in dir(Colors):
            if not callable(getattr(Colors, attr)) and not attr.startswith("__"):
                if not attr in ("__doc__", "__module__", "__weakref__"):
                    color_data[attr] = getattr(Colors, attr)

        return color_data


# color_by_word = {
#     "no": Gray,  # of
#     "mo": Blue,  # also, else
#     "wo": Gray,  #
#     "wa": Gray,  # be
#     "ni": Orange,  # To, with
#     # "de": (255, 165, 0),  # Means, method
#     # "wa": (0, 255, 0),
#     # "ga": (128, 128, 128),  # Subject Marker (Gray)
#     # "wo": (128, 128, 128),  # Direct Object Marker (Gray)
#     "zankoku": DarkRed,  # Cruel
#     "tenshi": Yellow,  # Angle
#     "yō ni": LightBlue,  # Like
#     "shonen": Purple,  # Young Boy
#     "yo": Red,  # Oh
#     "shinwa": Orange,  # A Legend
#     "nare": Green,  # Become
#     "aoi": DarkBlue,  # Blue
#     "kaze": LightBlue,  # Light Sky Blue
#     "ima": Green,  # Now
#     "mune": Red,  # The Heart
#     "doa": Brown,  # The Door
#     "tataitemo": Orange,  # Knocking
#     "watashi": DarkRed,  # Me
#     "dake": Green,  # Only
#     "tada": Yellow,  # Nothing special / nothing but
#     "mitsumete": DarkBlue,  # Look At1
#     "hohoenderu": Yellow,  # Are Smiling
#     "anata": DarkRed,  # You
#     "sotto": LightBlue,  # Gently
#     "fureru": Pink,  # Touching
#     "mono": Gray,  # Something
#     "motomeru": Green,  # Seeking Out (Green)
#     "koto": Gray,  # It (Red)
#     "muchuu": Pink,  # Obsessed with (Pink)
#     "unmei": DarkOrange,  # Fate (Orange)
#     "sae": Gray,  # Even
#     "mada": Gray,  # Yet (Gray)
#     "shiranai": DarkPurple,  # Don't Know
#     "itaikena": Orange,  # Innocent Eyes
#     "hitomi": Blue,  # Eyes (Blue)
#     "dakedo": DarkRed,  # But (Maroon)
#     "itsuka": Orange,  # Someday (Orange)
#     "kizuku": Yellow,  # Notice (Yellow)
#     "deshou": Green,  # I Suppose (Green)
#     "sono": Orange,  # That (Orange)
#     "senaka": DarkOrange,  # Back (Gray)
#     "hane": Yellow,  # Feathers/Wings (Yellow)
#     "aru": Green,  # Exists (Green)
#     "aru koto": Green,  # Exists (Green)
#     "koto": Blue,  # Thing (Blue)
#     "haruka": DarkBlue,  # Far (Navy Blue)
#     "mirai": LightBlue,  # Future (Light Blue)
#     "mezasu": Green,  # Aim (Green)
#     "tame": Orange,  # For (Orange)
#     "hane": Yellow,  # Feathers/Wings (Yellow)
#     "hotobashiru": Blue,  # Surging (Red)
#     "atsui": Red,  # Hot (Orange)
#     "patosu": Purple,  # Pathos (Purple)
#     "omoide": Orange,  # Memories (Orange)
#     "uragiru": Red,  # Betraying (Red)
#     "nara": Green,  # if
#     "teze": DarkPurple,
#     "madobe": LightBlue,
#     "kara": Gray,
#     "yagate": Yellow,
#     "tobitatsu": DarkGreen,
#     "kono": Gray,
#     "sora": LightBlue,
#     "daite": Orange,
#     "kagayaku": Yellow,
#     "hito": Blue,
#     "vasu": Pink,
#     "Saisho": Yellow,
#     "Nibanme": Gray,
#     "boku": Green,  # I
#     "agerarenain": Orange,  # cant help you
#     "tōtatsuten": DarkBlue,  # point of reach
#     "kakenukete": Yellow,  # dashing through
#     "sukoshi": Pink,  # a bit
#     "toki": Cyan,  # time
#     "tsuyosa": Red,  # strength
#     "dakara": Orange,  # Because
#     "fukkatsu": Purple,  # revival
#     "mezame": Yellow,  # awakening
#     "no": Blue,  # of
#     "kokoro": Red,  # heart
#     "kita": Cyan,  # has come
#     "toki": Green,  # At times
#     "kako": LightBlue,  # past
#     "takaku": DarkPurple,  # higher
#     "mo": DarkBlue,  # also
#     "janaku": DarkGreen,  # Isnt it
#     "mezame": Brown,  # awakening
#     "kagayakanaku": Pink,  # not shine
#     "tokoro": Cyan,  # place
#     "hibi": Blue,  # days
#     "mikata": Green,  # an ally
#     "darō": Orange,  # I guess
#     "shi": DarkGreen,  # making
#     "kita": Red,  # has come
#     "mo": Yellow,  # also
#     "dakara": Purple,  # so
#     "nagara": LightBlue,  # While
#     "dokoka": DarkPurple,  # somewhere
#     "samayō": DarkBlue,
#     "toberu": Brown,  # soar
#     "naru": Green,  # will
#     "fumitodomaru": DarkBlue,  # Stay on
#     "yuku": Yellow,  # proceed
#     "itami": Red,  # pain
#     "no": Pink,  # of
#     "made": Green,  # until
#     "teki": DarkGreen,  # enemy
#     "yori": Orange,  # than
#     "toki": Cyan,  # time
#     "kure": Purple,  # please
#     "mo": Blue,  # also
#     "ugoite": LightBlue,  # move
#     "tsuketa": Brown,  # made
#     "ashi": DarkBlue,  # legs
#     "shite": DarkGreen,  # are
#     "tabun": Yellow,  # likely
#     "mayotta": Purple,  # got lost
#     "waratterun": Pink,  # laughing
#     "fukkatsu": Red,  # revival
#     "toki": Cyan,  # time
#     "tomattetara": Orange,  # If staying
#     "yowasa": Red,  # Weakness
#     "dare": Orange,
#     "konna": Brown,
#     "nakushita": DarkBlue,
#     "kimi": DarkPurple,
#     "mitsukete": Yellow,
#     "yasashisa": Green,
#     "wakatterun": LightBlue,
#     "yoake": LightBlue,
#     "saikō": Purple,
#     "ikki": Red,
#     "mahi": DarkPurple,
#     "ano": DarkBlue,
#     "sekai": Blue,  # world
#     "kuzuresō": Orange,
#     "ato": Green,  # more
#     "saa": Brown,
#     "teitara": Yellow,  # If is
#     "wa": Gray,  #
#     "yeah": Gray,  #
#     "saikou": LightBlue,  # highest
# }

# Partikel-Bedeutungen:
# no = Besitz / Zusammenhang
# ni = Ziel / Bestimmung
# de = Methode / Mittel
# ga = previous word was the subject
# wo = previous word was the object
# made = ... und Basta.
# na = <Adjektiv> na <Nomen>
