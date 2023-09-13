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
