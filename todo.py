"""
To-Do List Application (CodSoft Internship - Task 1)
Features: add, view, update, complete, delete, clear completed.
Tasks are saved to tasks.json so they persist between runs.
"""

import json
import os
from datetime import datetime

FILE_NAME = "tasks.json"
PRIORITIES = ("High", "Medium", "Low")


def load_tasks():
    if os.path.exists(FILE_NAME):
        try:
            with open(FILE_NAME, "r") as f:
                return json.load(f)
        except (json.JSONDecodeError, OSError):
            print("Could not read saved tasks. Starting fresh.")
    return []


def save_tasks(tasks):
    with open(FILE_NAME, "w") as f:
        json.dump(tasks, f, indent=4)


def get_number(prompt, tasks):
    """Ask for a task number and return a valid index, or None."""
    try:
        n = int(input(prompt))
        if 1 <= n <= len(tasks):
            return n - 1
    except ValueError:
        pass
    print("Invalid task number.")
    return None


def choose_priority():
    p = input("Priority (High/Medium/Low) [Medium]: ").strip().capitalize()
    return p if p in PRIORITIES else "Medium"


def view_tasks(tasks):
    if not tasks:
        print("\nYour to-do list is empty.")
        return
    print("\n" + "=" * 60)
    print(f"{'No.':<4}{'Status':<8}{'Priority':<10}{'Due':<12}Task")
    print("-" * 60)
    for i, t in enumerate(tasks, 1):
        status = "[x]" if t["done"] else "[ ]"
        print(f"{i:<4}{status:<8}{t['priority']:<10}{t['due'] or '-':<12}{t['title']}")
    print("=" * 60)
    done = sum(t["done"] for t in tasks)
    print(f"Completed: {done}/{len(tasks)}")


def add_task(tasks):
    title = input("Task description: ").strip()
    if not title:
        print("Task cannot be empty.")
        return
    due = input("Due date (YYYY-MM-DD, optional): ").strip()
    if due:
        try:
            datetime.strptime(due, "%Y-%m-%d")
        except ValueError:
            print("Invalid date format. Due date skipped.")
            due = ""
    tasks.append({"title": title, "priority": choose_priority(),
                  "due": due, "done": False})
    save_tasks(tasks)
    print("Task added.")


def update_task(tasks):
    view_tasks(tasks)
    if not tasks:
        return
    i = get_number("Task number to update: ", tasks)
    if i is None:
        return
    t = tasks[i]
    new_title = input(f"New description [{t['title']}]: ").strip()
    if new_title:
        t["title"] = new_title
    if input("Change priority? (y/n): ").strip().lower() == "y":
        t["priority"] = choose_priority()
    new_due = input(f"New due date [{t['due'] or '-'}] (YYYY-MM-DD): ").strip()
    if new_due:
        try:
            datetime.strptime(new_due, "%Y-%m-%d")
            t["due"] = new_due
        except ValueError:
            print("Invalid date. Due date unchanged.")
    save_tasks(tasks)
    print("Task updated.")


def complete_task(tasks):
    view_tasks(tasks)
    if not tasks:
        return
    i = get_number("Task number to mark done/undone: ", tasks)
    if i is not None:
        tasks[i]["done"] = not tasks[i]["done"]
        save_tasks(tasks)
        print("Status updated.")


def delete_task(tasks):
    view_tasks(tasks)
    if not tasks:
        return
    i = get_number("Task number to delete: ", tasks)
    if i is not None:
        removed = tasks.pop(i)
        save_tasks(tasks)
        print(f"Deleted: {removed['title']}")


def clear_completed(tasks):
    before = len(tasks)
    tasks[:] = [t for t in tasks if not t["done"]]
    save_tasks(tasks)
    print(f"Removed {before - len(tasks)} completed task(s).")


def main():
    tasks = load_tasks()
    actions = {
        "1": view_tasks,
        "2": add_task,
        "3": update_task,
        "4": complete_task,
        "5": delete_task,
        "6": clear_completed,
    }
    while True:
        print("\n--- TO-DO LIST ---")
        print("1. View tasks")
        print("2. Add task")
        print("3. Update task")
        print("4. Mark task done/undone")
        print("5. Delete task")
        print("6. Clear completed tasks")
        print("7. Exit")
        choice = input("Choose an option (1-7): ").strip()
        if choice == "7":
            print("Goodbye!")
            break
        action = actions.get(choice)
        if action:
            action(tasks)
        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()
