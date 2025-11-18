transactions = [100, 250, -50, 300, -100, 400]
index = 0
while index < len(transactions):
    if transactions[index] < 0:
        print(f"Found a negative transaction: {transactions[index]}")
        break  # Exit the loop when a negative transaction is found
    print(f"Processing transaction: {transactions[index]}")
    index += 1
else:
    print("No negative transactions found.")