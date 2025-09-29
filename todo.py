
import os

TODO_FILE = "todo.txt"

def load_tasks():
    tasks = []
    if os.path.exists(TODO_FILE):
        with open(TODO_FILE, "r") as f:
            for line in f:
                tasks.append(line.strip())
    return tasks

def save_tasks(tasks):
    with open(TODO_FILE, "w") as f:
        for task in tasks:
            f.write(task + "\n")

def add_task(tasks, task):
    tasks.append(task)
    print(f"Added task: {task}")

def remove_task(tasks, task_index):
    if 0 <= task_index < len(tasks):
        removed_task = tasks.pop(task_index)
        print(f"Removed task: {removed_task}")
    else:
        print("Invalid task number.")

def view_tasks(tasks):
    if not tasks:
        print("No tasks in the to-do list.")
    else:
        print("Your To-Do List:")
        for i, task in enumerate(tasks):
            print(f"{i}. {task}")

def main():
    tasks = load_tasks()

    while True:
        print("\n--- To-Do List Manager ---")
        print("1. Add Task")
        print("2. Remove Task")
        print("3. View Tasks")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            task = input("Enter the task to add: ")
            add_task(tasks, task)
            save_tasks(tasks)
        elif choice == "2":
            view_tasks(tasks)
            try:
                task_index = int(input("Enter the number of the task to remove: "))
                remove_task(tasks, task_index)
                save_tasks(tasks)
            except ValueError:
                print("Invalid input. Please enter a number.")
        elif choice == "3":
            view_tasks(tasks)
        elif choice == "4":
            print("Exiting To-Do List Manager. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()


