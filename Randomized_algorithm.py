"""The randomized selection algorithm randomly chooses a pivot and partitions the array around this pivot, placing elements smaller than
the pivot on one side and larger ones on the other. The search is then narrowed to the side containing the desired k-th smallest element,
offering efficient performance in most cases despite the possibility of worst-case scenarios."""

import random


# Defining the randomized partition function
def randomized_partition(arr, low, high):
    # Randomly selecting a pivot index
    pivot_index = random.randint(low, high)

    # Swapping the pivot with the last element
    arr[pivot_index], arr[high] = arr[high], arr[pivot_index]

    pivot = arr[high]
    i = low - 1

    # Moving elements smaller than pivot to the left
    for j in range(low, high):
        if arr[j] < pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]

    # Swapping the pivot to its correct position
    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    return i + 1


# Defining the randomized quickselect function
def randomized_quickselect(arr, low, high, k):
    # Returning the element if only one element is left
    if low == high:
        return arr[low]

    # Partitioning the array and getting the pivot index
    pivot_index = randomized_partition(arr, low, high)

    # Checking if the pivot is the k-th smallest element
    if k == pivot_index:
        return arr[k]
    elif k < pivot_index:
        return randomized_quickselect(arr, low, pivot_index - 1, k)
    else:
        return randomized_quickselect(arr, pivot_index + 1, high, k)


# Defining the main randomized select function
def randomized_select(arr, k):
    # Calling randomized quickselect on the whole array
    return randomized_quickselect(arr, 0, len(arr) - 1, k)


# Defining the array and k value
arr = [12, 3, 5, 7, 19, 1]
k = 2

# Using randomized select
result_randomized = randomized_select(arr, k)
print(f"Randomized result: {result_randomized}")
