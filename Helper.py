from random import randint


Transparent = (0, 0, 0, 0)
White = (255, 255, 255)
Light = (222, 222, 222)
Gray = (128, 128, 128)
Blue = (0, 0, 255)
Green = (0, 255, 0)
Dark = (22, 22, 22)
Black = (0, 0, 0)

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
