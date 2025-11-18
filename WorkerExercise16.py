def input_set(name):
    n = int(input(f"How many numbers in {name}? "))
    result_set = set()
    for i in range(n):
        num = int(input(f"Enter number {i + 1} for {name}: "))
        result_set.add(num)
    return result_set

def process_sets():
    set1 = input_set("set1")
    set2 = input_set("set2")

    sym_diff = set1 ^ set2
    print("Symmetric Difference:", sym_diff)
    print("Is set1 a subset of set2?", set1.issubset(set2))
    print("Is set2 a superset of set1?", set2.issuperset(set1))
