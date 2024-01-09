from Verse import Verse
from Translation import *

Verses = [
    # Verse("Sora desu",
    #       "Be sky",
    #       [
    #           Translation("Sora", "sky"),
    #           Translation("desu", "Be"),
    #       ]),
    Verse("Zankoku na tenshi no you ni",
          "Like a cruel angle",
          [
              Translation("Zankoku", "cruel"),
              Translation("na", ""),
              Translation("tenshi", "angle"),
            #   Translation("tenshi", "A angle", [1, 3]),
              Translation("no", ""),
              Translation("you ni", "Like")
          ]),
    Verse("Shonen yo, shinwa ni nare",
          "Oh young boy, become a legend!",
          [
              Translation("Shonen", "young boy"),
              Translation("yo,", "Oh"),
              Translation("shinwa", "legend"),
            #   Translation("shinwa", "a legend"),
              Translation("ni"),
              Translation("nare", "become")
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
    Verse("Aoi kaze ga ima",
          "A blue wind is now",
          [
              Translation("Aoi", "blue"),
              Translation("kaze", "wind"), 
              Translation("ga"),
              Translation("ima", "now"), 
          ], 2),
    Verse("mune no doa wo tataitemo",
          "knocking at the door of the heart",
          [
              Translation("Mune", "the heart"),  
              Translation("no", "of"),  
              Translation("doa", "the door"), 
              Translation("wo"),
              Translation("tataitemo", "knocking at") 
          ]),
    Verse("Watashi dake wo tada mitsumete",
          "Only look at nothing but me",
          [
              Translation("Watashi", "me"),  
              Translation("dake", "Only"), 
              Translation("wo"), 
              Translation("tada", "nothing but"),  
              Translation("mitsumete", "look at") 
          ]),
    Verse("Hohoendereu anata",
          "You smile",
          [
              Translation("Hohoenderu", "smile"), 
              Translation("anata", "you") 
          ]),
    Verse("Sotto fureru mono",
          "Something gently touching",
          [
              Translation("Sotto", "gently"),
              Translation("fureru", "touching"),
              Translation("mono", "Something")
          ]),
    Verse("Motomeru koto ni muchuu de",
          "Obsessed with the act of seeking",
          [
              Translation("Motomeru", "seeking"),
              Translation("koto", "the act of"),
              Translation("ni", "with"),
              Translation("muchuu", "Obsessed"),
              Translation("de")
          ]),
    Verse("Unmei sae mada shiranai itaikena hitomi",
          "Your helpless eyes even don't know your fate yet",
          [
              Translation("Unmei", "fate"),
              Translation("sae", "even"),
              Translation("mada", "yet"),
              Translation("shiranai", "don't know"),
              Translation("itaikena", "helpless"),
              Translation("hitomi", "eyes"),
          ]),


    Verse("Dakedo itsuka kizuku deshō",
          "But someday you will propably notice",
          [
              Translation("Dakedo", "But"),
              Translation("itsuka", "someday"),
              Translation("kizuku", "notice"),
              Translation("deshō", "propably"),
          ]),
    Verse("Sono senaka ni wa",
          "On that back,",
          [
              Translation("Sono", "that"),
              Translation("senaka", "back"),
              Translation("ni", "On"),
              Translation("wa"),
          ]),
    Verse("Haruka mirai mezasu tame no",
          "to aim for a far future,",
          [
              Translation("Haruka", "far"),
              Translation("mirai", "future"),
              Translation("mezasu", "to aim"),
              Translation("tame", "for"),
              Translation("no", ""),
          ]),
    Verse("Hane ga aru koto...",
          "there are feathers",
          [
              Translation("Hane", "feathers"),
              Translation("ga"),
              Translation("aru koto", "there are"),
          ]),
    Verse("Zankoku na tenshi no te-ze",
          "The cruel angle's thesis",
          [
              Translation("Zankoku", "cruel"),
              Translation("na"),
              Translation("tenshi", "angle's"),
              Translation("no", ""),
              Translation("te-ze", "thesis"),
          ]),
    Verse("Madobe kara yagate tobitatsu",
          "soon takes flight through the window",
          [
              Translation("Madobe", "the window"),
              Translation("kara", "through"),
              Translation("yagate", "soon"),
              Translation("tobitatsu", "takes flight"),
          ]),
    Verse("Hotobashiru atsui patosu de",
          "With bursting hot pathos",
          [
              Translation("Hotobashiru", "bursting"),
              Translation("atsui", "hot"),
              Translation("patosu", "pathos"),
              Translation("de"),
          ]),
    Verse("Omoide wo uragiru nara",
          "If you betray your memories",
          [
              Translation("Omoide", "memories"),
              Translation("wo", ""),
              Translation("uragiru", "betray"),
              Translation("nara", "If"),
          ]),
    Verse("Kono sora wo daite kagayaku",
          "Embrace this sky and shine",
          [
              Translation("Kono", "this"),
              Translation("sora", "sky"),
              Translation("wo", ""),
              Translation("daite", "Embrace"),
              Translation("kagayaku", "shine"),
          ]),
    Verse("Shonen yo, shinwa ni nare",
          "Oh young boy, become a legend!",
          [
              Translation("Shonen", "young boy"),
              Translation("yo,", "Oh"),
              Translation("shinwa", "a legend"),
              Translation("ni"),
              Translation("nare", "become")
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