from Verse import Verse
from Translation import Translation


from WordType import WordType


Verses = [
    Verse("Zankoku na tenshi no you ni",
          "Like a cruel angle",
          [
              Translation("Zankoku", "cruel", WordType.Adjective),
              Translation("na", "", WordType.Particle),
              Translation("tenshi", "angle", WordType.Subject),
              Translation("no", "", WordType.Particle),
              Translation("you ni", "Like", WordType.Conjunction)
          ]),
    Verse("Shonen yo, shinwa ni nare",
          "Yo young boy, become a legend!",
          [
              Translation("Shonen", "young boy", WordType.Vocative),
              Translation("yo,", "Yo", WordType.Interjection),
              Translation("shinwa", "a legend", WordType.Object),
              Translation("ni", "", WordType.Particle),
              Translation("nare", "become", WordType.Verb)
          ]),
    Verse("Aoi kaze ga ima mune no doa wo tataitemo",
          "A blue wind is now knocking at the heart's door",
          [
              Translation("Aoi", "blue", WordType.Adjective),
              Translation("kaze", "wind", WordType.Subject),
              Translation("ga", "(subj)", WordType.Particle),
              Translation("ima", "now", WordType.Preposition),
              Translation("mune", "heart", WordType.Object),
              Translation("no", "'s", WordType.Possession),
              Translation("doa", "door", WordType.Specification),
              Translation("wo", "(obj)", WordType.Particle),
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
