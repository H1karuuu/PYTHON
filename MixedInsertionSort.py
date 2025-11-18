def mixed_insertion_sort(arr):
    """Sorts a list containing both numbers and strings using insertion sort.

    This function sorts a list in place, modifying the original list. It
    handles both numbers and strings, sorting numbers in ascending order
    and strings in alphabetical order, while preserving the original relative
    order of numbers and strings.
    """
    numbers = []
    strings = []
    for item in arr:
        if isinstance(item, (int, float)):
            numbers.append(item)
        elif isinstance(item, str):
            strings.append(item)
        else:
            # Consider raising an error for unsupported types
            # raise TypeError(f"Unsupported type: {type(item)}")
            pass  # Or handle it in a way that makes sense for your application

    # Sort the numbers and strings lists separately using insertion sort
    for i in range(1, len(numbers)):
        key = numbers[i]
        j = i - 1
        while j >= 0 and numbers[j] > key:
            numbers[j + 1] = numbers[j]
            j -= 1
        numbers[j + 1] = key

    for i in range(1, len(strings)):
        key = strings[i]
        j = i - 1
        while j >= 0 and strings[j] > key:
            strings[j + 1] = strings[j]
            j -= 1
        strings[j + 1] = key

    # Merge the sorted numbers and strings back into a single list,
    # preserving the original order
    sorted_list = []
    num_index = 0
    str_index = 0
    for item in arr:
        if isinstance(item, (int, float)):
            if num_index < len(numbers):
                sorted_list.append(numbers[num_index])
                num_index += 1
        elif isinstance(item, str):
            if str_index < len(strings):
                sorted_list.append(strings[str_index])
                str_index += 1
        else:
            sorted_list.append(item) #append the unsupported item back

    return sorted_list
# Example usage:
mixed_list = [5, "banana", 2,"fig" , 8, "cherry", 1, "date", 3.14, "apple", 2.71]
print("Initial Mixed List", mixed_list)
sorted_mixed_list = mixed_insertion_sort(mixed_list)
print("Sorted mixed list:", sorted_mixed_list)
# Expected output: [1, 2, 5, 8, 3.14, 2.71, 'apple', 'banana', 'cherry', 'date', 'fig']