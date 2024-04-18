from random import randint
import time
from logging import *
from os import path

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


def get_reversed_list(original_list):
    return original_list[::-1]


def get_absolute_path(relative_path: str):
    """Gets the path where the current file directory is joined with the relative path."""
    file_directory = path.dirname(path.abspath(__file__))
    return path.join(file_directory, relative_path)


def str0(float):
    return str(int(float))


def str2(float):
    return str(round(float, 2))


def str3(float):
    return str(round(float, 3))


def get_value_on_linear_function(
    x, point1: tuple[float, float], point2: tuple[float, float]
):
    # Get y value on linear function that is defined by point1 and point2
    y = (point2[1] - point1[1]) / (point2[0] - point1[0]) * (x - point1[0]) + point1[1]
    return y


def get_value_on_linear_function_clamped(
    x,
    point1: tuple[float, float],
    point2: tuple[float, float],
    clamp_min: float,
    clamp_max: float,
):
    """Get y value on linear function that is defined by point1 and point2 (maybe with clamping)."""
    y = get_value_on_linear_function(x, point1, point2)
    y = clamp(y, clamp_min, clamp_max)
    return y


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


def remove_nonletters(text, allow_whitespace=True, allowed_nonletters=["'", ",", "!"]):
    if allow_whitespace:
        return "".join(
            char
            for char in text
            if char.isalpha() or char in allowed_nonletters or char == " "
        )
    else:
        return "".join(
            char for char in text if char.isalpha() or char in allowed_nonletters
        )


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


def for_each_combination(items, action):
    """Calls the given action for each distinct combination of two items."""
    for i in range(len(items)):
        for j in range(i + 1, len(items)):
            item1 = items[i]
            item2 = items[j]
            action(item1, item2)


def create_list_if_not(object):
    """Convert the object to a list if it is no list yet."""
    return [object] if not isinstance(object, list) else object


def element_at(items: list, index: int, default=None):
    """Gets the elemtent at the given index or the default value."""
    return items[index] if index < len(items) else default


def join_string(items: list, splitter=", ", converter=lambda x: str(x)):
    """Joins list to string using the given convert function."""
    return splitter.join(converter(item) for item in items)


def rename_path(filepath, new_filename: str):
    """Renames the file/path."""
    # Split the old path into directory path and filename
    # Split the path into directory, filename, and extension
    directory, filename = path.split(filepath)
    filename_without_extension, extension = path.splitext(filename)

    new_filename = (
        new_filename.replace("<fullname>", filename)
        .replace("<name>", filename_without_extension)
        .replace("<extension>", extension)
    )

    # Join the directory path with the new filename
    new_path = path.join(directory, new_filename)

    return new_path


def json_get(json_object, identifier: str, default=None):
    """Gets a value from a json object."""
    return json_object[identifier] if identifier in json_object else default


def json_set(json_object, identifier: str, value):
    """Sets a value from a json object."""
    json_object[identifier] = value
