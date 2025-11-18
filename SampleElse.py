# Example 1: Checking if a store is open in Makati
opening_time = 10
closing_time = 21
current_hour = 9

if current_hour >= opening_time and current_hour < closing_time:
    print("The store is open.")
else:
    print("The store is closed.")

# Example 2: Determining a student's grade
grade = int(input("Enter a number "))

if grade >= 90:
    print("Excellent")
elif grade >= 80:
    print("Good")
elif grade >= 70:
    print("Average")
else:
    print("Needs Improvement")