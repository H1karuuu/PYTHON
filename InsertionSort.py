def insertion_sort(arr):
    """Sorts a list of numbers using insertion sort."""
    for i in range(1, len(arr)):  # Iterate through the unsorted portion
        key = arr[i]  # The current element to be inserted
        j = i - 1  # Index of the last element in the sorted portion
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]  # Shift elements in the sorted portion to the right
            j -= 1
        arr[j + 1] = key  # Insert the 'key' into its correct position
    return arr

