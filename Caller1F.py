import Worker1F

numbers = []
user_input = input("Enter numbers separated by spaces: ")

number_str = ''
for ch in user_input:
    if ch != ' ':
        number_str += ch
    else:
        if number_str:  
            numbers.append(int(number_str))
            number_str = ''

if number_str:
    numbers.append(int(number_str))

print(f"Initial list: {numbers}")
sorted_numbers = Worker1F.insertion_sort(numbers)
print("Sorted list:", sorted_numbers)