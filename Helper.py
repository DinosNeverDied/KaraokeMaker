from random import randint

# Regular colors
Transparent = (0, 0, 0, 0)
White = (255, 255, 255)
Light = (222, 222, 222)
Gray = (128, 128, 128)
Blue = (0, 0, 255)
Green = (0, 255, 0)
Dark = (22, 22, 22)
Black = (0, 0, 0)
# Vibrant and natural-inspired colors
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

def str0(float):
    return str(int(float))

def str2(float):
    return str(round(float, 2))

def clamp(value, min_val, max_val):
    return min(max(value, min_val), max_val)

# Function e.g.: lambda x: x % 2 == 0
def find_index_where(list, function):
    for index, item in enumerate(list):
        if function(item):
            return index
    return None


def calculate_average(float_list):
    # Check if the list is empty to avoid division by zero
    if len(float_list) == 0:
        return 0.0  # Return 0.0 as the average for an empty list

    # Calculate the average
    average = sum(float_list) / len(float_list)
    return average


def remove_nonletters(text, allow_whitespace=True):
    if allow_whitespace:
        return ''.join(char for char in text if char.isalpha() or char == ' ')
    else:
        return ''.join(char for char in text if char.isalpha())


def get_random_color():
    return (randint(0, 255), randint(0, 255), randint(0, 255))


def find_index_of_list_in_list(list, bigger_list):
    """
    bigger_list = ["a", "b", "c", "d", "e"] 
    list= ["c", "d"]

    Then it returns 2, because "c" and "d" start at index 2.
    """
    for index in range(len(bigger_list)):

        match = True
        for added_index, item in enumerate(list):
            item_in_bigger_list = bigger_list[index + added_index]
            if item == item_in_bigger_list:
                match = True
            else:
                match = False
                break

        if match == True:
            return index

    return -1


def for_each_distinct_pair(items, action):
    for i in range(len(items)):
        for j in range(i + 1, len(items)):
            item1 = items[i]
            item2 = items[j]
            action(item1, item2)