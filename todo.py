def add_task(tasks, text):
    tasks.append({"text": text, "done": False})
    return tasks

def list_tasks(tasks):
    for i, task in enumerate(tasks, 1):
                status = "✓" if task["done"] else " "
                print(f"{i}. [{status}] {task['text']}")

def done_task(tasks, number):
    if 1 <= number <= len(tasks):
        tasks[number - 1]["done"] = True
    else:
        print("Invalid task number.")

tasks = []

while True:
    command = input("Введите команду: ")
    if command == "add":
        text = input("Введите текст задачи: ")
        tasks = add_task(tasks, text)
    elif command == "list":
        list_tasks(tasks)
    elif command.startswith("done "):
        number = command[5:]
        if number.isdigit():
            done_task(tasks, int(number))
        else:
            print("Неверный номер задачи.")
    elif command == "exit":
        break   
    else:
        print("Неизвестная команда.")