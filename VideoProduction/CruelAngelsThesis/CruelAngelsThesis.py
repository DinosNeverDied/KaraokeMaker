from Japanese.BilingualVerse import BilingualVerse
from Japanese.EnglishJapaneseTranslation import *

Verses = [
    # Verse("Sora desu",
    #       "Be sky",
    #       [
    #           Translation("Sora", "sky"),
    #           Translation("desu", "Be"),
    #       ]),
    BilingualVerse(
        "Zankoku na tenshi no you ni",
        "Like a cruel angle",
        [
            EnglishJapaneseTranslation("Zankoku", "cruel"),
            EnglishJapaneseTranslation("na", ""),
            EnglishJapaneseTranslation("tenshi", "angle"),
            #   Translation("tenshi", "A angle", [1, 3]),
            EnglishJapaneseTranslation("no", ""),
            EnglishJapaneseTranslation("you ni", "Like"),
        ],
    ),
    BilingualVerse(
        "Shonen yo, shinwa ni nare",
        "Oh young boy, become a legend!",
        [
            EnglishJapaneseTranslation("Shonen", "young boy"),
            EnglishJapaneseTranslation("yo,", "Oh"),
            EnglishJapaneseTranslation("shinwa", "legend"),
            #   Translation("shinwa", "a legend"),
            EnglishJapaneseTranslation("ni"),
            EnglishJapaneseTranslation("nare", "become"),
        ],
    ),
    # Verse("Aoi kaze ga ima mune no doa wo tataitemo",
    #       "A blue wind is now knocking at the door of the heart",
    #       [
    #           Translation("Aoi", "blue"),
    #           Translation("kaze", "wind"),
    #           Translation("ga"),
    #           Translation("ima", "now"),
    #           Translation("mune", "the heart"),
    #           Translation("no", "of"),
    #           Translation("doa", "the door"),
    #           Translation("wo"),
    #           Translation("tataitemo", "knocking at")
    #       ]),
    BilingualVerse(
        "Aoi kaze ga ima",
        "A blue wind is now",
        [
            EnglishJapaneseTranslation("Aoi", "blue"),
            EnglishJapaneseTranslation("kaze", "wind"),
            EnglishJapaneseTranslation("ga"),
            EnglishJapaneseTranslation("ima", "now"),
        ],
        2,
    ),
    BilingualVerse(
        "mune no doa wo tataitemo",
        "knocking at the door of the heart",
        [
            EnglishJapaneseTranslation("Mune", "the heart"),
            EnglishJapaneseTranslation("no", "of"),
            EnglishJapaneseTranslation("doa", "the door"),
            EnglishJapaneseTranslation("wo"),
            EnglishJapaneseTranslation("tataitemo", "knocking at"),
        ],
    ),
    BilingualVerse(
        "Watashi dake wo tada mitsumete",
        "Only look at nothing but me",
        [
            EnglishJapaneseTranslation("Watashi", "me"),
            EnglishJapaneseTranslation("dake", "Only"),
            EnglishJapaneseTranslation("wo"),
            EnglishJapaneseTranslation("tada", "nothing but"),
            EnglishJapaneseTranslation("mitsumete", "look at"),
        ],
    ),
    BilingualVerse(
        "Hohoendereu anata",
        "You smile",
        [
            EnglishJapaneseTranslation("Hohoenderu", "smile"),
            EnglishJapaneseTranslation("anata", "you"),
        ],
    ),
    BilingualVerse(
        "Sotto fureru mono",
        "Something gently touching",
        [
            EnglishJapaneseTranslation("Sotto", "gently"),
            EnglishJapaneseTranslation("fureru", "touching"),
            EnglishJapaneseTranslation("mono", "Something"),
        ],
    ),
    BilingualVerse(
        "Motomeru koto ni muchuu de",
        "Obsessed with the act of seeking",
        [
            EnglishJapaneseTranslation("Motomeru", "seeking"),
            EnglishJapaneseTranslation("koto", "the act of"),
            EnglishJapaneseTranslation("ni", "with"),
            EnglishJapaneseTranslation("muchuu", "Obsessed"),
            EnglishJapaneseTranslation("de"),
        ],
    ),
    BilingualVerse(
        "Unmei sae mada shiranai itaikena hitomi",
        "Your helpless eyes even don't know your fate yet",
        [
            EnglishJapaneseTranslation("Unmei", "fate"),
            EnglishJapaneseTranslation("sae", "even"),
            EnglishJapaneseTranslation("mada", "yet"),
            EnglishJapaneseTranslation("shiranai", "don't know"),
            EnglishJapaneseTranslation("itaikena", "helpless"),
            EnglishJapaneseTranslation("hitomi", "eyes"),
        ],
    ),
    BilingualVerse(
        "Dakedo itsuka kizuku deshō",
        "But someday you will propably notice",
        [
            EnglishJapaneseTranslation("Dakedo", "But"),
            EnglishJapaneseTranslation("itsuka", "someday"),
            EnglishJapaneseTranslation("kizuku", "notice"),
            EnglishJapaneseTranslation("deshō", "propably"),
        ],
    ),
    BilingualVerse(
        "Sono senaka ni wa",
        "On that back,",
        [
            EnglishJapaneseTranslation("Sono", "that"),
            EnglishJapaneseTranslation("senaka", "back"),
            EnglishJapaneseTranslation("ni", "On"),
            EnglishJapaneseTranslation("wa"),
        ],
    ),
    BilingualVerse(
        "Haruka mirai mezasu tame no",
        "to aim for a far future,",
        [
            EnglishJapaneseTranslation("Haruka", "far"),
            EnglishJapaneseTranslation("mirai", "future"),
            EnglishJapaneseTranslation("mezasu", "to aim"),
            EnglishJapaneseTranslation("tame", "for"),
            EnglishJapaneseTranslation("no", ""),
        ],
    ),
    BilingualVerse(
        "Hane ga aru koto...",
        "there are feathers",
        [
            EnglishJapaneseTranslation("Hane", "feathers"),
            EnglishJapaneseTranslation("ga"),
            EnglishJapaneseTranslation("aru koto", "there are"),
        ],
    ),
    BilingualVerse(
        "Zankoku na tenshi no te-ze",
        "The cruel angle's thesis",
        [
            EnglishJapaneseTranslation("Zankoku", "cruel"),
            EnglishJapaneseTranslation("na"),
            EnglishJapaneseTranslation("tenshi", "angle's"),
            EnglishJapaneseTranslation("no", ""),
            EnglishJapaneseTranslation("te-ze", "thesis"),
        ],
    ),
    BilingualVerse(
        "Madobe kara yagate tobitatsu",
        "soon takes flight through the window",
        [
            EnglishJapaneseTranslation("Madobe", "the window"),
            EnglishJapaneseTranslation("kara", "through"),
            EnglishJapaneseTranslation("yagate", "soon"),
            EnglishJapaneseTranslation("tobitatsu", "takes flight"),
        ],
    ),
    BilingualVerse(
        "Hotobashiru atsui patosu de",
        "With bursting hot pathos",
        [
            EnglishJapaneseTranslation("Hotobashiru", "bursting"),
            EnglishJapaneseTranslation("atsui", "hot"),
            EnglishJapaneseTranslation("patosu", "pathos"),
            EnglishJapaneseTranslation("de"),
        ],
    ),
    BilingualVerse(
        "Omoide wo uragiru nara",
        "If you betray your memories",
        [
            EnglishJapaneseTranslation("Omoide", "memories"),
            EnglishJapaneseTranslation("wo", ""),
            EnglishJapaneseTranslation("uragiru", "betray"),
            EnglishJapaneseTranslation("nara", "If"),
        ],
    ),
    BilingualVerse(
        "Kono sora wo daite kagayaku",
        "Embrace this sky and shine",
        [
            EnglishJapaneseTranslation("Kono", "this"),
            EnglishJapaneseTranslation("sora", "sky"),
            EnglishJapaneseTranslation("wo", ""),
            EnglishJapaneseTranslation("daite", "Embrace"),
            EnglishJapaneseTranslation("kagayaku", "shine"),
        ],
    ),
    BilingualVerse(
        "Shonen yo, shinwa ni nare",
        "Oh young boy, become a legend!",
        [
            EnglishJapaneseTranslation("Shonen", "young boy"),
            EnglishJapaneseTranslation("yo,", "Oh"),
            EnglishJapaneseTranslation("shinwa", "a legend"),
            EnglishJapaneseTranslation("ni"),
            EnglishJapaneseTranslation("nare", "become"),
        ],
    ),
    # Verse("____",
    #       "____",
    #       [
    #           Translation("___", "___"),
    #       ]),
    # Verse("____",
    #       "____",
    #       [
    #           Translation("___", "___"),
    #       ]),
    # Verse("____",
    #       "____",
    #       [
    #           Translation("___", "___"),
    #       ]),
]

# Verses = [
#     Verse("Saisho no vasu",
#           "First verse",
#           [
#               Translation("Saisho no", "First"),
#               Translation("vasu", "verse"),
#           ]),
#     Verse("Nibanme no vasu",
#           "Second verse",
#           [
#               Translation("Nibanme no", "vasu"),
#               Translation("vasu", "verse"),
#           ]),
#           ]
# for _ in range(2):
#     Verses.extend(Verses)
