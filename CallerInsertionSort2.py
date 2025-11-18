import InsertionSort

strings = ["cherry", "banana","fig" , "date", "apple"]
print("Initial list of strings", strings)
sorted_strings = InsertionSort.insertion_sort(strings)
print("Sorted list of strings:", sorted_strings) # Output: ['apple', 'banana', 'cherry', 'date', 'fig']