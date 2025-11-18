# Parallel arrays
VALIDITEMS = [106, 108, 307, 405, 457, 688]
VALIDPRICES = [0.59, 0.99, 4.50, 15.99, 17.50, 39.00]

invalid_count = 0

# Loop
while True:
    item_number = int(input("Enter Number or 999 to quit: "))

    # Check if the user want to quit
    if item_number == 999:
        break

    # Check if the item number is in the VALIDITEMS array
    if item_number in VALIDITEMS:
        index = VALIDITEMS.index(item_number)
        price = VALIDPRICES[index]
        print(f"Item: {item_number} || Price: {price:.2f}")
        print("Item is available")
    else:
        print("0 Items had invalid numbers")
        print("Item not found")
        invalid_count += 1

# Display the number of invalid entries
print(f"{invalid_count} item(s) had invalid numbers")
