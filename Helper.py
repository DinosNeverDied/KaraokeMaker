# Function e.g.: lambda x: x % 2 == 0
def find_index_where(list, function):
    for index, item in enumerate(list):
        if function(item):
            return index
    return None
