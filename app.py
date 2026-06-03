import csv
import os

# In-memory list of task titles (each task is a single string).
todos = []

# File used to persist tasks between runs.
FILENAME = "todos.csv"


def add_one_task(title):
    """Add a new task by title. Empty/whitespace-only titles are ignored."""
    if title is None:
        return False
    title = title.strip()
    if not title:
        return False
    todos.append(title)
    return True


def print_list():
    """Print all tasks with their 1-based position."""
    if not todos:
        print("No tasks yet. Add one to get started!")
        return
    print("\nYour tasks:")
    for position, title in enumerate(todos, start=1):
        print(f"  {position}. {title}")


def delete_task(number_to_delete):
    """Delete a task by its 1-based list position. Out-of-range numbers are ignored."""
    if number_to_delete < 1 or number_to_delete > len(todos):
        return False
    todos.pop(number_to_delete - 1)
    return True


def save_todos():
    """Write the current tasks to todos.csv, one title per row."""
    with open(FILENAME, "w", newline="") as file:
        writer = csv.writer(file)
        for title in todos:
            writer.writerow([title])


def load_todos():
    """Load tasks from todos.csv into memory. Starts empty if the file is missing."""
    todos.clear()
    if not os.path.exists(FILENAME):
        return
    with open(FILENAME, "r", newline="") as file:
        reader = csv.reader(file)
        for row in reader:
            if row and row[0].strip():
                todos.append(row[0])


def menu():
    """Run the interactive command-line menu loop."""
    load_todos()

    while True:
        print("\n===== Todo List =====")
        print("1) Add task")
        print("2) List tasks")
        print("3) Delete task")
        print("4) Save tasks")
        print("5) Load tasks")
        print("6) Quit")

        choice = input("Choose an option (1-6): ").strip()

        if choice == "1":
            title = input("New task title: ")
            if add_one_task(title):
                save_todos()
                print("Task added.")
            else:
                print("Title cannot be empty. Task not added.")
        elif choice == "2":
            print_list()
        elif choice == "3":
            print_list()
            if not todos:
                continue
            raw = input("Number of the task to delete: ").strip()
            try:
                number = int(raw)
            except ValueError:
                print("Please enter a valid number.")
                continue
            if delete_task(number):
                save_todos()
                print("Task deleted.")
            else:
                print("That number is not in the list.")
        elif choice == "4":
            save_todos()
            print("Tasks saved to todos.csv.")
        elif choice == "5":
            load_todos()
            print("Tasks loaded from todos.csv.")
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Please choose 1, 2, 3, 4, 5, or 6.")


if __name__ == "__main__":
    menu()
