import InsertionSort

numbers = [5, 2, 9, 1, 5, 6]
print (f"Initial list: ", numbers)
sorted_numbers = InsertionSort.insertion_sort(numbers)
print("Sorted list:", sorted_numbers)  # Output: [1, 2, 5, 5, 6, 9]