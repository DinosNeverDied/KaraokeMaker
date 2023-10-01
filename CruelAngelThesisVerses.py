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

# Particle meanings:
# ni = target
# de = method/means 

White = (255, 255, 255)

Verses = [
    Verse("Zankoku na tenshi no you ni",
          "Like a cruel angle",
          [
              Translation("Zankoku", "cruel"),
              Translation("na"),
              Translation("tenshi", "angle", [1, 3]),
              Translation("no"),
              Translation("you ni", "Like")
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
              Translation("no", "of the"),  
              Translation("doa", "the door"), 
              Translation("wo"),
              Translation("tataitemo", "knocking") 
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
          "Obsessed with seeking it out",
          [
              Translation("Motomeru", "seeking _ out"),
              Translation("koto", "it"),
              Translation("ni"),
              Translation("muchuu", "Obsessed with"),
              Translation("de")
          ]),
    Verse("Unmei sae mada shiranai itaikena hitomi",
          "Your innocent eyes don't know your fate yet ",
          [
              Translation("Unmei", "fate"),
              Translation("sae", "even"),
              Translation("mada", "yet"),
              Translation("shiranai", "don't know"),
              Translation("itaikena", "innocent eyes"),
              Translation("hitomi", "eyes"),
          ]),


    Verse("Dakedo itsuka kizuku deshou",
          "But it seems that someday you'll notice",
          [
              Translation("Dakedo", "But"),
              Translation("itsuka", "someday"),
              Translation("kizuku", "will notice"),
              Translation("deshou", "it seems"),
          ]),
    Verse("Sono senaka ni wa",
          "That back,",
          [
              Translation("Sono", "that"),
              Translation("senaka", "back"),
              Translation("ni", "On"),
              Translation("wa"),
          ]),
    Verse("Haruka mirai mezasu tame no",
          "aiming for a far future,",
          [
              Translation("Haruka", "far"),
              Translation("mirai", "future"),
              Translation("mezasu", "aim"),
              Translation("tame", "for"),
              Translation("no", ""),
          ]),
    Verse("Hane ga aru koto...",
          "has feathers",
          [
              Translation("Hane", "feathers"),
              Translation("ga"),
              Translation("aru", "has"),
              Translation("koto", "", White),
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
# Will soon take flight through the window
          "will soon take flight through the window",
          [
              Translation("Madobe", "the window"),
              Translation("kara", "through"),
              Translation("yagate", "soon"),
              Translation("tobitatsu", "will take flight", [0, 2, 3]),
          ]),
    Verse("Hotobashiru atsui patosu de",
          "With bursting hot pathos",
          [
              Translation("Hotobashiru", "Bursting"),
              Translation("atsui", "hot"),
              Translation("patosu", "pathos"),
              Translation("de"),
          ]),
    Verse("Omoide wo uragiru nara",
          "",
          [
              Translation("Omoide", ""),
              Translation("wo", ""),
              Translation("uragiru", ""),
              Translation("nara", ""),
          ]),
    Verse("O-zora wo daite kagayaku",
          "",
          [
              Translation("O-zora", ""),
              Translation("wo", ""),
              Translation("daite", ""),
              Translation("kagayaku", ""),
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
