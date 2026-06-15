import os

FILE_NAME = "tasks.txt"

def show_tasks(tasks):
    print("\n--- Your To-Do List ---")
    if not tasks:
        print("Your list is empty.")
    else:
        for index, task in enumerate(tasks, start=1):
            print(f"{index}. {task}")

# 1. Load existing tasks from the file if it exists
tasks = []
if os.path.exists(FILE_NAME):
    with open(FILE_NAME, "r") as file:
        tasks = [line.strip() for line in file.readlines()]

while True:
    show_tasks(tasks)
    print("\nOptions: [1] Add Task [2] Delete Task [3] Exit")
    choice = input("Choose an option: ")

    if choice == "1":
        new_task = input("Enter the task: ")
        tasks.append(new_task)
    elif choice == "2":
        show_tasks(tasks)
        try:
            task_num = int(input("Enter the number to delete: "))
            tasks.pop(task_num - 1)
        except (ValueError, IndexError):
            print("Invalid number!")
    elif choice == "3":
        # 2. Save tasks to the file before exiting
        with open(FILE_NAME, "w") as file:
            for task in tasks:
                file.write(task + "\n")
        print("Tasks saved! Goodbye.")
        break
    else:
        print("Invalid choice.")