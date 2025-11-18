def mixed_insertion_sort(data):
    for i in range(1, len(data)):
        key = data[i]
        j = i - 1
        while j >= 0 and data[j]["age"] > key["age"]:
            data[j + 1] = data[j]
            j -= 1
        data[j + 1] = key

def get_user_input():
    users = []
    n = int(input("Enter number of users: "))
    
    for _ in range(n):
        name = input("Enter name: ")
        age = int(input("Enter age: "))
        gender = input("Enter gender: ")
        users.append({"name": name, "age": age, "gender": gender})
    
    return users
