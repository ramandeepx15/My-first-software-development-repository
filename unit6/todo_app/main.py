# Unit 6 - Consolidate Task 1: To-do list manager (run this file)

from storage import load_tasks, save_tasks
from tasks import (
    add_task,
    clear_completed,
    count_tasks,
    delete_task,
    edit_task,
    format_task,
    mark_completed,
)

PRIORITIES = {"1": "High", "2": "Medium", "3": "Low"}


def get_task_number(prompt):
    """Ask for a task number and return it, or None if it is not a number."""
    try:
        return int(input(prompt))
    except ValueError:
        print("Please enter a number.")
        return None


def choose_priority():
    """Ask for a priority and return it; Medium is used if the choice is invalid."""
    choice = input("Priority - 1. High  2. Medium  3. Low: ").strip()
    return PRIORITIES.get(choice, "Medium")


def show_tasks(tasks):
    """Print every task and a summary line."""
    if not tasks:
        print("\nYour to-do list is empty.")
        return
    print("\n--- To-Do List ---")
    for number, task in enumerate(tasks, start=1):
        print(format_task(number, task))
    total, completed, pending = count_tasks(tasks)
    print(f"\n{total} task(s): {completed} completed, {pending} pending")


def handle_add(tasks):
    title = input("Task title: ")
    if not title.strip():
        print("Task title cannot be empty.")
        return
    add_task(tasks, title, choose_priority())
    print("Task added.")


def handle_complete(tasks):
    show_tasks(tasks)
    number = get_task_number("Task number to mark as completed: ")
    if number is not None:
        print("Task completed." if mark_completed(tasks, number) else "No task with that number.")


def handle_edit(tasks):
    show_tasks(tasks)
    number = get_task_number("Task number to edit: ")
    if number is not None:
        new_title = input("New title: ")
        print("Task updated." if edit_task(tasks, number, new_title) else "Invalid number or empty title.")


def handle_delete(tasks):
    show_tasks(tasks)
    number = get_task_number("Task number to delete: ")
    if number is not None:
        removed = delete_task(tasks, number)
        print(f"Deleted '{removed['title']}'." if removed else "No task with that number.")


def handle_clear(tasks):
    print(f"Removed {clear_completed(tasks)} completed task(s).")


MENU = {
    "1": ("View tasks", show_tasks),
    "2": ("Add a task", handle_add),
    "3": ("Mark a task as completed", handle_complete),
    "4": ("Edit a task", handle_edit),
    "5": ("Delete a task", handle_delete),
    "6": ("Clear completed tasks", handle_clear),
}


def main():
    tasks = load_tasks()
    print("=== To-Do List Manager ===")

    while True:
        print("\nMenu:")
        for key, (label, _) in MENU.items():
            print(f"{key}. {label}")
        print("7. Exit")

        choice = input("Choose an option: ").strip()
        if choice == "7":
            print("Tasks saved. Goodbye!")
            break
        if choice in MENU:
            MENU[choice][1](tasks)
            save_tasks(tasks)
        else:
            print("Invalid choice, please try again.")


if __name__ == "__main__":
    main()
