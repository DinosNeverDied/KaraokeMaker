from colorsys import *
from Helper import *
import math


def rgb255_to_hsv(r, g, b):
    return rgb_to_hsv(r / 255.0, g / 255.0, b / 255.0)


def hsv_to_rgb255(h, s, v):
    (r, g, b) = hsv_to_rgb(h, s, v)
    return (255 * r, 255 * g, 255 * b)


def normalize_color(color):
    """Makes the color into a consistent style."""
    (hue, sat, val) = rgb255_to_hsv(
        *color
    )  # * unpacks in same way like (r, g, b) = color

    val = clamp(val, 0.55, 0.95)
    sat = clamp(sat, 0.1, 0.8)

    new_color = hsv_to_rgb255(hue, sat, val)
    return new_color


def change_saturation(color, delta: float):
    (hue, sat, val) = rgb255_to_hsv(*color)

    sat = clamp(sat + delta, 0, 1)

    new_color = hsv_to_rgb255(hue, sat, val)
    return new_color


def change_brightness(color, delta: float):
    (hue, sat, val) = rgb255_to_hsv(*color)

    val = clamp(val + delta, 0, 1)

    new_color = hsv_to_rgb255(hue, sat, val)
    return new_color


def average_color(firstColor, secondColor, firstColorPortion=0.5):
    """Calculate the average color by averaging the R, G, and B components"""
    secondColorPortion = 1 - firstColorPortion
    r = firstColorPortion * firstColor[0] + secondColorPortion * secondColor[0]
    g = firstColorPortion * firstColor[1] + secondColorPortion * secondColor[1]
    b = firstColorPortion * firstColor[2] + secondColorPortion * secondColor[2]
    return (r, g, b)


def get_distanced_color(word, color, color_to_dissociate, min_distance):
    """
    input_color = (255, 240, 240)
    color_to_distance_from = (255, 255, 255)
    desired_distance = 120
    result = (255, 180, 180) or (215, 200, 200) - both are possible choices
    """

    if min_distance == 0:
        return color

    r1, g1, b1 = color
    r2, g2, b2 = color_to_dissociate

    color_distance = max(1, abs(r1 - r2) + abs(g1 - g2) + abs(b1 - b2))

    if color_distance < min_distance:
        delta = min_distance - color_distance
        delta_third = delta / 3.0
        new_color = (
            int(r1 - delta_third),
            int(g1 - delta_third),
            int(b1 - delta_third),
        )
        return new_color

    return color


def get_perceived_color_distance_unnormalized(color1, color2):
    r1, g1, b1 = color1
    r2, g2, b2 = color2

    r = r1 - r2
    g = g1 - g2
    b = b1 - b2
    r_mean = (r1 + r2) / 2

    return math.sqrt(
        (512 + r_mean) / 256 * r**2  # >> 8 is same as dividing by 256
        + 4 * g**2
        + (767 - r_mean) / 256 * b**2
    )


def get_euclidean_color_distance_unnormalized(color1, color2):
    r1, g1, b1 = color1
    r2, g2, b2 = color2

    return math.sqrt((r1 - r2) ** 2 + (g1 - g2) ** 2 + (b1 - b2) ** 2)


maximum_perceived_distance = get_perceived_color_distance_unnormalized(White, Black)
maximum_euclidean_distance = get_euclidean_color_distance_unnormalized(White, Black)


def get_perceived_color_distance(color1, color2):
    """Calculates a normalized distance (from 0 to 1) between two colors meaningful to the eyes (https://www.compuphase.com/cmetric.htm)."""
    return (
        get_perceived_color_distance_unnormalized(color1, color2)
        / maximum_perceived_distance
    )


def get_euclidean_color_distance(color1, color2):
    """Calculates a normalized Euclidean distance (from 0 to 1) between two colors."""
    return (
        get_euclidean_color_distance_unnormalized(color1, color2)
        / maximum_euclidean_distance
    )
