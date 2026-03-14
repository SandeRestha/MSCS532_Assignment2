import random
import time

# ----- Merge Sort -----

# Merge Sort algorithm using the divide and conquer strategy
def merge_sort(arr):
    # Base case: if the array has one or zero elements, it is already sorted
    if len(arr) <= 1:
        return arr

    # Divide the array into two halves
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])   # Recursively sort the left half
    right = merge_sort(arr[mid:])  # Recursively sort the right half

    # Combine the sorted halves
    return merge(left, right)


# Helper function that merges two sorted lists into one sorted list
def merge(left, right):
    result = []  # List to store the merged result
    i = 0        # Pointer for the left list
    j = 0        # Pointer for the right list

    # Compare elements from both lists and append the smaller one
    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    # Append any remaining elements from the left list
    result.extend(left[i:])

    # Append any remaining elements from the right list
    result.extend(right[j:])

    return result


# ----- Quick Sort -----

# Quick Sort algorithm using divide and conquer
def quick_sort(arr):
    # Base case: arrays of length 0 or 1 are already sorted
    if len(arr) <= 1:
        return arr

    # Select a pivot element (middle element in this implementation)
    pivot = arr[len(arr)//2]

    # Partition the array into elements smaller than, equal to,
    # and greater than the pivot
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]

    # Recursively sort the left and right partitions and combine them
    return quick_sort(left) + middle + quick_sort(right)


# ----- Performance Test -----

# Number of elements in the dataset
n = 10000

# Create different types of datasets for testing
sorted_data = list(range(n))                 # Already sorted data
reverse_data = list(range(n, 0, -1))         # Reverse sorted data
random_data = [random.randint(0, n) for _ in range(n)]  # Random data

# Store datasets in a dictionary for easier iteration
datasets = {
    "Sorted": sorted_data,
    "Reverse": reverse_data,
    "Random": random_data
}

# Test both algorithms on each dataset
for name, data in datasets.items():
    arr1 = data.copy()  # Copy dataset for Merge Sort
    arr2 = data.copy()  # Copy dataset for Quick Sort

    # Measure execution time for Merge Sort
    start = time.time()
    merge_sort(arr1)
    merge_time = time.time() - start

    # Measure execution time for Quick Sort
    start = time.time()
    quick_sort(arr2)
    quick_time = time.time() - start

    # Print results for the current dataset
    print(name)
    print("Merge Sort:", merge_time)
    print("Quick Sort:", quick_time)
    print()