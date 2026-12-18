def add_task(tasks, text):
    tasks.append({"text": text, "done": False})
    return tasks

def list_tasks(tasks):
    for i, task in enumerate(tasks, 1):
                status = "✓" if task["done"] else " "
                print(f"{i}. [{status}] {task['text']}")