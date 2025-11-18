import timeit
import matplotlib.pyplot as plt

def linear_function(n):
    """
    A function with O(n) time complexity.
    """
    total = 0
    for i in range(n):
        total += i
    return total

def quadratic_function(n):
    """
    A function with O(n^2) time complexity.
    """
    total = 0
    for i in range(n):
        for j in range(n):
            total += i * j
    return total

# Input sizes to test
input_sizes = [10, 100, 1000, 2000, 3000, 4000, 5000]  # Increased range for better visualization
linear_times = []
quadratic_times = []

# Measure execution times
for n in input_sizes:
    linear_time = timeit.timeit(lambda: linear_function(n), number=10)  # Increased number for more accurate measurement
    quadratic_time = timeit.timeit(lambda: quadratic_function(n), number=10)
    linear_times.append(linear_time)
    quadratic_times.append(quadratic_time)

# Plot the results
plt.figure(figsize=(10, 6))  # Added figure size for better readability
plt.plot(input_sizes, linear_times, label='O(n) - Linear', marker='o')
plt.plot(input_sizes, quadratic_times, label='O(n^2) - Quadratic', marker='o')
plt.xlabel('Input Size (n)')
plt.ylabel('Execution Time (seconds)')
plt.title('Comparison of O(n) and O(n^2) Time Complexity')
plt.legend()
plt.grid(True)  # Added grid for easier reading
plt.show()