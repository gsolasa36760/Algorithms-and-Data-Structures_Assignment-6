"""The deterministic selection algorithm divides the input array into small groups, sorting each group and finding the median.
A pivot is selected from these medians, and the array is partitioned based on this pivot.
The process continues recursively, narrowing down the search space until the desired k-th smallest element is found."""

# Defining the median of medians function
def median_of_medians(arr):
    # Sorting small arrays of 5 or fewer elements
    if len(arr) <= 5:
        return sorted(arr)[len(arr) // 2]

    # Dividing the array into groups of 5 elements
    groups = [arr[i:i + 5] for i in range(0, len(arr), 5)]

    # Finding the median of each group by sorting
    medians = [sorted(group)[len(group) // 2] for group in groups]

    # Recursively finding the median of medians
    pivot = median_of_medians(medians)

    # Partitioning the array based on the pivot
    left = [x for x in arr if x < pivot]
    right = [x for x in arr if x > pivot]

    # Calculating the number of elements less than the pivot
    k = len(left)

    # Recursing on the left or right side based on the position of k
    if k == len(arr) // 2:
        return pivot
    elif k > len(arr) // 2:
        return median_of_medians(left)
    else:
        return median_of_medians(right)


# Defining the deterministic select function
def deterministic_select(arr, k):
    # Finding the pivot using median of medians
    pivot = median_of_medians(arr)

    # Partitioning the array into left and right of the pivot
    left = [x for x in arr if x < pivot]
    right = [x for x in arr if x > pivot]

    # Calculating the number of elements smaller than the pivot
    k_left = len(left)

    # Recursing based on the position of k
    if k < k_left:
        return deterministic_select(left, k)
    elif k > k_left:
        return deterministic_select(right, k - k_left - 1)
    else:
        return pivot


# Defining the array and k value
arr = [12, 3, 5, 7, 19, 1]
k = 2

# Using deterministic select
result_deterministic = deterministic_select(arr, k)
print(f"Deterministic result: {result_deterministic}")

