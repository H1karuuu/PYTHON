import WorkerExcercise13

def Main():
    tuple1, tuple2 = WorkerExcercise13.input_names()

    while True:
        name = input("Enter a student's name (or 'exit' to quit): ")
        if name.lower() == 'exit':
            break
        
        result = WorkerExcercise13.check_name_in_tuples(name, tuple1, tuple2)
        print(result)


Main()