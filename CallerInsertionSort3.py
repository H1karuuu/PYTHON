import InsertionSort

tuples = [(3, 'c'), (1, 'a'), (4, 'd'), (2, 'b')]
print("Initial list of tuples", tuples)
sorted_tuples = InsertionSort.insertion_sort(tuples)
print("Sorted list of tuples:", sorted_tuples)  # Output: [(1, 'a'), (2, 'b'), (3, 'c'), (4, 'd')]