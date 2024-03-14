from BilingualVerse import BilingualVerse
from WordTranslation import *

Verses = [
    # Verse("Sora desu",
    #       "Be sky",
    #       [
    #           Translation("Sora", "sky"),
    #           Translation("desu", "Be"),
    #       ]),
    BilingualVerse("Zankoku na tenshi no you ni",
          "Like a cruel angle",
          [
              TermTranslation("Zankoku", "cruel"),
              TermTranslation("na", ""),
              TermTranslation("tenshi", "angle"),
            #   Translation("tenshi", "A angle", [1, 3]),
              TermTranslation("no", ""),
              TermTranslation("you ni", "Like")
          ]),
    BilingualVerse("Shonen yo, shinwa ni nare",
          "Oh young boy, become a legend!",
          [
              TermTranslation("Shonen", "young boy"),
              TermTranslation("yo,", "Oh"),
              TermTranslation("shinwa", "legend"),
            #   Translation("shinwa", "a legend"),
              TermTranslation("ni"),
              TermTranslation("nare", "become")
          ]),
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
    BilingualVerse("Aoi kaze ga ima",
          "A blue wind is now",
          [
              TermTranslation("Aoi", "blue"),
              TermTranslation("kaze", "wind"), 
              TermTranslation("ga"),
              TermTranslation("ima", "now"), 
          ], 2),
    BilingualVerse("mune no doa wo tataitemo",
          "knocking at the door of the heart",
          [
              TermTranslation("Mune", "the heart"),  
              TermTranslation("no", "of"),  
              TermTranslation("doa", "the door"), 
              TermTranslation("wo"),
              TermTranslation("tataitemo", "knocking at") 
          ]),
    BilingualVerse("Watashi dake wo tada mitsumete",
          "Only look at nothing but me",
          [
              TermTranslation("Watashi", "me"),  
              TermTranslation("dake", "Only"), 
              TermTranslation("wo"), 
              TermTranslation("tada", "nothing but"),  
              TermTranslation("mitsumete", "look at") 
          ]),
    BilingualVerse("Hohoendereu anata",
          "You smile",
          [
              TermTranslation("Hohoenderu", "smile"), 
              TermTranslation("anata", "you") 
          ]),
    BilingualVerse("Sotto fureru mono",
          "Something gently touching",
          [
              TermTranslation("Sotto", "gently"),
              TermTranslation("fureru", "touching"),
              TermTranslation("mono", "Something")
          ]),
    BilingualVerse("Motomeru koto ni muchuu de",
          "Obsessed with the act of seeking",
          [
              TermTranslation("Motomeru", "seeking"),
              TermTranslation("koto", "the act of"),
              TermTranslation("ni", "with"),
              TermTranslation("muchuu", "Obsessed"),
              TermTranslation("de")
          ]),
    BilingualVerse("Unmei sae mada shiranai itaikena hitomi",
          "Your helpless eyes even don't know your fate yet",
          [
              TermTranslation("Unmei", "fate"),
              TermTranslation("sae", "even"),
              TermTranslation("mada", "yet"),
              TermTranslation("shiranai", "don't know"),
              TermTranslation("itaikena", "helpless"),
              TermTranslation("hitomi", "eyes"),
          ]),


    BilingualVerse("Dakedo itsuka kizuku deshō",
          "But someday you will propably notice",
          [
              TermTranslation("Dakedo", "But"),
              TermTranslation("itsuka", "someday"),
              TermTranslation("kizuku", "notice"),
              TermTranslation("deshō", "propably"),
          ]),
    BilingualVerse("Sono senaka ni wa",
          "On that back,",
          [
              TermTranslation("Sono", "that"),
              TermTranslation("senaka", "back"),
              TermTranslation("ni", "On"),
              TermTranslation("wa"),
          ]),
    BilingualVerse("Haruka mirai mezasu tame no",
          "to aim for a far future,",
          [
              TermTranslation("Haruka", "far"),
              TermTranslation("mirai", "future"),
              TermTranslation("mezasu", "to aim"),
              TermTranslation("tame", "for"),
              TermTranslation("no", ""),
          ]),
    BilingualVerse("Hane ga aru koto...",
          "there are feathers",
          [
              TermTranslation("Hane", "feathers"),
              TermTranslation("ga"),
              TermTranslation("aru koto", "there are"),
          ]),
    BilingualVerse("Zankoku na tenshi no te-ze",
          "The cruel angle's thesis",
          [
              TermTranslation("Zankoku", "cruel"),
              TermTranslation("na"),
              TermTranslation("tenshi", "angle's"),
              TermTranslation("no", ""),
              TermTranslation("te-ze", "thesis"),
          ]),
    BilingualVerse("Madobe kara yagate tobitatsu",
          "soon takes flight through the window",
          [
              TermTranslation("Madobe", "the window"),
              TermTranslation("kara", "through"),
              TermTranslation("yagate", "soon"),
              TermTranslation("tobitatsu", "takes flight"),
          ]),
    BilingualVerse("Hotobashiru atsui patosu de",
          "With bursting hot pathos",
          [
              TermTranslation("Hotobashiru", "bursting"),
              TermTranslation("atsui", "hot"),
              TermTranslation("patosu", "pathos"),
              TermTranslation("de"),
          ]),
    BilingualVerse("Omoide wo uragiru nara",
          "If you betray your memories",
          [
              TermTranslation("Omoide", "memories"),
              TermTranslation("wo", ""),
              TermTranslation("uragiru", "betray"),
              TermTranslation("nara", "If"),
          ]),
    BilingualVerse("Kono sora wo daite kagayaku",
          "Embrace this sky and shine",
          [
              TermTranslation("Kono", "this"),
              TermTranslation("sora", "sky"),
              TermTranslation("wo", ""),
              TermTranslation("daite", "Embrace"),
              TermTranslation("kagayaku", "shine"),
          ]),
    BilingualVerse("Shonen yo, shinwa ni nare",
          "Oh young boy, become a legend!",
          [
              TermTranslation("Shonen", "young boy"),
              TermTranslation("yo,", "Oh"),
              TermTranslation("shinwa", "a legend"),
              TermTranslation("ni"),
              TermTranslation("nare", "become")
          ]),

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