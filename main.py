import functions


todos = []

while True:
    user_action = input("Type an action: add, show, edit, complete or exit: ")
    user_action = user_action.strip()

    #match user_action:
    if user_action.startswith("add"):
        todo = user_action[4:]
        print(todo + 'is added')

        todos = functions.read_file()

        todos.append(todo + "\n")

        functions.write_file(todos)

    elif user_action.startswith("show"):
        todos = functions.read_file()

        for index, item in enumerate(todos):
            item = item.strip()
            print(f"{index+1}.{item}")


    elif user_action.startswith("edit"):
        try:
            number: int = int(user_action[5:])
            number = number - 1
            new_todo = input("New todo action: ")

            todos = functions.read_file()

            todos[number] = new_todo + '\n'

            functions.write_file(todos)

        except ValueError:
            print("Invalid input. Type 'add' or 'show' or 'edit' or 'complete' or 'exit'")
            continue


    elif user_action.startswith("complete"):
        try:
            number = int(user_action[9:])
            number = number - 1

            todos = functions.read_file()

            print(f"{todos[number].strip('\n')} completed.")
            todos.pop(number)

            functions.write_file(todos)
        except IndexError:
            print("Invalid input. Type 'add' or 'show' or 'edit' or 'complete' or 'exit'")
            continue

    elif user_action.startswith("exit"):
        break

    else:
        print("Invalid input. Type 'add' or 'show' or 'edit' or 'complete' or 'exit'")

print("Goodbye!")