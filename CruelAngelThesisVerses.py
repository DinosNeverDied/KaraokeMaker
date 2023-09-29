from Verse import Verse
from Translation import Translation


from WordType import WordType

# Vibrant and natural-inspired colors
Red = ((173, 45, 45))

White = (255, 255, 255)
SunflowerYellow = (255, 195, 18)
LushGreen = (0, 170, 85)
TurquoiseBlue = (0, 150, 167)
CoralOrange = (255, 87, 51)
SeafoamGreen = (85, 214, 170)
RosePink = (255, 133, 148)
EarthBrown = (150, 75, 0)
LavenderPurple = (150, 111, 214)
SunsetRed = (255, 94, 77)
OceanBlue = (0, 56, 168)
MountainGray = (128, 128, 128)
LeafGreen = (74, 178, 72)
GoldenYellow = (255, 223, 0)
WarmCocoa = (139, 69, 19)
AzureBlue = (0, 127, 255)
EmeraldGreen = (0, 204, 102)
CrimsonRed = (220, 20, 60)
SandyBeige = (244, 164, 96)
AmethystPurple = (153, 102, 204)
DaisyYellow = (255, 204, 0)
MossyGreen = (0, 128, 0)
TangerineOrange = (255, 165, 0)
SkyGray = (135, 206, 235)
CharcoalGray = (54, 69, 79)
PlumPurple = (221, 160, 221)
ButtercreamYellow = (255, 253, 208)
ForestBrown = (139, 69, 19)
RoseGold = (183, 110, 121)
RoyalBlue = (65, 105, 225)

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


Verses = [
    Verse("Zankoku na tenshi no you ni",
          "Like a cruel angle",
          [
              Translation("Zankoku", "cruel", (192, 57, 43),
                          WordType.Adjective),
              Translation("na", "", White, WordType.Particle),
              Translation("tenshi", "angle",  (255, 235, 156),
                          WordType.Subject, [1, 3]),
              Translation("no", "", White, WordType.Particle),
              Translation("you ni", "Like", (130, 170, 190),
                          WordType.Conjunction)
          ]),
    Verse("Shonen yo, shinwa ni nare",
          "Oh young boy, become a legend!",
          [
              Translation("Shonen", "young boy",
                          (128, 128, 255), WordType.Vocative),
              Translation("yo,", "Oh", (255, 204, 102), WordType.Interjection),
              Translation("shinwa", "a legend",
                          (255, 165, 0), WordType.Object),
              Translation("ni", "", White, WordType.Particle),
              Translation("nare", "become", (0, 128, 0), WordType.Verb)
          ]),
    Verse("Aoi kaze ga ima mune no doa wo tataitemo",
          "A blue wind is now knocking at the door of the heart",
          [
              Translation("Aoi", "blue", (0, 0, 255), WordType.Adjective),
              Translation("kaze", "wind", (135, 206, 235),
                          WordType.Subject),  # Light Sky Blue
              Translation("ga", "", White,
                          WordType.Particle),  # Orange
              Translation("ima", "now", (0, 128, 0),
                          WordType.Preposition),  # Green
              Translation("mune", "the heart", (173, 45, 45),
                          WordType.Object),  # Red
              Translation("no", "of the", (128, 0, 128),
                          WordType.Possession),  # Purple
              Translation("doa", "the door", (139, 69, 19),
                          WordType.Specification),  # Saddle Brown
              Translation("wo", "", White, WordType.Particle),
              Translation("tataitemo", "knocking",
                          (255, 99, 71), WordType.Verb)  # Tomato
          ]),
    Verse("Watashi dake wo tada mitsumete",
          "Only look at me",
          [
              Translation("Watashi", "me", (173, 45, 45),
                          WordType.Object),  # Red
              Translation("dake", "Only", (0, 128, 0),
                          WordType.Adverb),  # Green
              Translation("wo", "", (255, 215, 0), WordType.Object),  # Gold
              Translation("tada", "Only", (0, 128, 0),
                          WordType.Adverb),  # Green
              Translation("mitsumete", "look at", (0, 0, 128),
                          WordType.Verb)  # Navy Blue
          ]),
    Verse("Hohoendereu Anata",
          "While you are smiling",
          [
              Translation("Hohoenderu", "are smiling",
                          (255, 255, 204), WordType.Verb),  # Pale Yellow
              Translation("anata", "you", (173, 45, 45),
                          WordType.Subject)  # Red
          ])
]
