import json
import os

FILE_NAME = "tasks.json"

if os.path.exists(FILE_NAME):
    with open(FILE_NAME, "r") as file:
        try:
            tasks = json.load(file)
        except json.JSONDecodeError:
            tasks = {}
else:
    tasks = {}

def save_tasks():
    with open(FILE_NAME, "w") as file:
        json.dump(tasks, file, indent=4)

def menu():
    print("Welcome to TaskMgmt CLI Productivity Manager Box\n")
    while True:
        print(
            "\nWhat do you want to do?\n1. Create\n2. View\n3. Update\n4. Delete\n5."
            " Exit"
        )
        choice = int(input("Enter option = "))
        if choice == 1:
            num = int(input("Enter no of tasks to enter = "))
            for i in range(num):
                task = input(f"Enter task {i + 1}: ")
                priority = input("Enter priority: ")
                tasks[task] = priority
            save_tasks()
            print("Tasks added successfully!")
        elif choice == 2:
            if not tasks:
                print("No tasks available.")
            else:
                print("\n--- Your Tasks ---")
                for task, priority in tasks.items():
                    print(f"Task: {task} | Priority: {priority}")
        elif choice == 3:
            task = input("Enter the task name to update: ")
            if task in tasks:
                new_priority = input("Enter new priority: ")
                tasks[task] = new_priority
                save_tasks()
                print("Task updated!")
            else:
                print("Task not found.")
        elif choice == 4:
            task = input("Enter the task name to delete: ")
            if task in tasks:
                del tasks[task]
                save_tasks()
                print("Task deleted!")
            else:
                print("Task not found.")
        elif choice == 5:
            print("Exiting TaskMgmt Box. Goodbye!")
            break
        else:
            print("Invalid option. Please enter 1-5.")

menu()

    
