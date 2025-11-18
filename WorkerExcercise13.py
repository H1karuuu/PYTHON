def input_names():
    tuple1 = []
    tuple2 = []

    while True:
        name = input("Enter a student's name for tuple 1 (or 'done' to finish): ")
        if name.lower() == 'done':
            break
        tuple1.append(name)

    while True:
        name = input("Enter a student's name for tuple 2 (or 'done' to finish): ")
        if name.lower() == 'done':
            break
        tuple2.append(name)
    return tuple(tuple1), tuple(tuple2)

def check_name_in_tuples(name, t1, t2):
    name = name.lower() 
    t1 = tuple(item.lower() for item in t1)  
    t2 = tuple(item.lower() for item in t2) 

    if name in t1 and name in t2:
        return f"{name} is in both tuples."
    elif name in t1:
        return f"{name} is in tuple1."
    elif name in t2:
        return f"{name} is in tuple2."
    else:
        return f"{name} is not found in either tuple."