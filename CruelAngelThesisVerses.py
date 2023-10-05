from Verse import Verse
from Translation import Translation

# Use ChatGpt to ask for
# import openai
# # OpenAI GPT-3 API key (https://platform.openai.com/account/api-keys)
# OpenAiKey = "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"
# # Initialize the OpenAI API client
# openai.api_key = OpenAiKey
# # Define a prompt for generating color associations
# prompt = "Associate the word 'ocean' with a color:"
# # Generate color association using GPT-3
# response = openai.Completion.create(
#     engine="text-davinci-002",
#     prompt=prompt,
#     max_tokens=50  # Adjust max_tokens as needed
# )
# # Extract the generated color association from the response
# color_association = response.choices[0].text.strip()
# print(
#     f"The AI associates 'ocean' with the color: {color_association}")

# Partikel-Bedeutungen:
# no = Besitz / Zusammenhang
# ni = Ziel / Bestimmung
# de = Methode / Mittel
# ga = previous word was the subject
# wo = previous word was the object
# made = ... und Basta.
# na = Verbindet: <Adjektiv> na <Nomen>
White = (255, 255, 255)

Verses = [
    Verse("Zankoku na tenshi no you ni",
          "Like a cruel angle",
          [
              Translation("Zankoku", "cruel"),
              Translation("na", ""),
              Translation("tenshi", "angle"),#, [1, 3]),
              Translation("no", ""),
              Translation("you ni", "Like", color=(240, 225, 190))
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
    Verse("Aoi kaze ga ima mune no doa wo tataitemo",
          "A blue wind is now knocking at the door of the heart",
          [
              Translation("Aoi", "blue"),
              Translation("kaze", "wind"), 
              Translation("ga"),
              Translation("ima", "now"), 
              Translation("mune", "the heart"),  
              Translation("no", "of"),  
              Translation("doa", "the door"), 
              Translation("wo"),
              Translation("tataitemo", "knocking at") 
          ]),
    Verse("Watashi dake wo tada mitsumete",
          "Only look at me",
          [
              Translation("Watashi", "me"),  
              Translation("dake", "Only"), 
              Translation("wo"), 
              Translation("tada", "Only"),  
              Translation("mitsumete", "look at") 
          ]),
    Verse("Hohoendereu Anata",
          "While you are smiling",
          [
              Translation("Hohoenderu", "are smiling"), 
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


    Verse("Dakedo itsuka kizuku deshou",
          "But someday you will propably notice",
          [
              Translation("Dakedo", "But"),
              Translation("itsuka", "someday"),
              Translation("kizuku", "notice"),
              Translation("deshou", "propably"),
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
              Translation("tenshi", "The angel's", [0, 2]),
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
]