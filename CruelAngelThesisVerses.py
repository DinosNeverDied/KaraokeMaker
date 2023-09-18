from Verse import Verse
from Translation import Translation
from WordType import WordType

# class WordType(Enum):
#     Subject = 0
#     Object = 1
#     Verb = 2
#     Adjective = 3
#     Adverb = 4
#     Pronoun = 5  # he, she, they
#     Preposition = 6  # at, inside
#     Conjunction = 7  # and/or/when/while/like
#     Articels = 8  # the/a/an
#     Interjection = 9  # oh/wow
#     Vocative = 10  # Nilsi (, geh mir nich aufn Sack)
#     Fill = 11

Verses = [
    Verse("Zankoku na tenshi no you ni",
          "Like a cruel angle",
          [
              Translation("Zankoku na", "cruel", WordType.Adjective),
              Translation("tenshi", "angle", WordType.Subject),
              Translation("no", "", WordType.Fill),
              Translation("you ni", "Like", WordType.Conjunction)
          ]),
    Verse("Shonen yo, shinwa ni nare",
          "Yo young boy, become a legend!",
          [
              Translation("Shonen", "young boy", WordType.Vocative),
              Translation("yo", "Yo", WordType.Interjection),
              Translation("shinwa", "legend", WordType.Object),
              Translation("ni", "", WordType.Fill),
              Translation("nare", "become", WordType.Verb)
          ]),
    Verse("Aoi kaze ga ima mune no doa wo tataitemo",
          "A blue wind is now knocking at the heart's door",
          [
              Translation("Aoi", "blue", WordType.Adjective),
              Translation("kaze", "wind", WordType.Subject),
              Translation("ga", "(subj)", WordType.Subject),
              Translation("ima", "now", WordType.Preposition),
              Translation("mune", "heart", WordType.Object),
              Translation("no", "'s", WordType.Object),
              Translation("doa", "door", WordType.Object),
              Translation("wo", "(obj)", WordType.Object),
              Translation("tataitemo", "knocking", WordType.Verb),
          ]),
    Verse("Watashi dake wo tada mitsumete",
          "Only look at me",
          [
              Translation("Watashi", "me", WordType.Object),
              Translation("dake", "Only", WordType.Adverb),
              Translation("wo", "(obj)", WordType.Object),
              Translation("tada", "Only", WordType.Adverb),
              Translation("mitsumete", "look at", WordType.Verb),
          ]),
    # Verse("",
    #       ""),
    # [
    #     Translation("", ""),
    # ],
]
