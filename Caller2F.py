import Worker2F

users = Worker2F.get_user_input()
print("\nBefore sorting:")
for user in users:
    print(user)

Worker2F.mixed_insertion_sort(users)

print("\nAfter sorting by age (ascending):")
for user in users:
    print(user)
