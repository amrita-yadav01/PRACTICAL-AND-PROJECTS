FILE = "todo.txt"

def add_task(task):
    with open(FILE, "a") as f:
        f.write(task + "\n")

def view_tasks():
    with open(FILE, "r") as f:
        tasks = f.readlines()
    for i, task in enumerate(tasks):
        print(f"{i+1}. {task.strip()}")

def delete_task(num):
    with open(FILE, "r") as f:
        tasks = f.readlines()
    tasks.pop(num-1)
    with open(FILE, "w") as f:
        f.writelines(tasks)
