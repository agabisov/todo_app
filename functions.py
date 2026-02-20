FILEPATH = "todos.txt"


def read_file():
    with open(FILEPATH, "r") as file:
        todos_file = file.readlines()
    return todos_file

def write_file(todos_list, filepath = FILEPATH):
    with open(filepath, "w") as file:
        file.writelines(todos_list)