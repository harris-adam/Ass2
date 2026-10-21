# search.py
# Implementations of simple searching algorithms
# Starter Code from CSC 210
# Modified by: Harris Adam
# Source: Google search engine, CSC tutor 

# This version of linear search looks for
# *key* in *lst* and returns a boolean (True or False)
# depending on if it found it
def linear_search(lst, key):
    # Check every element in order until the key is found
    for item in lst:
        if item == key:
            return True
    return False

# This version of binary search looks for
# *key* in *lst* and returns a boolean (True or False)
# depending on if it found it
def binary_search(data, key):
    # data must already be sorted
    low = 0
    high = len(data) - 1
    while low <= high:
        mid = (low + high) // 2
        if data[mid] == key:
            return True
        elif data[mid] < key:
            low = mid + 1
        else:
            high = mid - 1
    return False
