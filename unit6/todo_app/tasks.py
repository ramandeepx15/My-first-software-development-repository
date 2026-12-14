"""Task functions: create, change and read tasks. No input() or print() here."""

from datetime import date


def create_task(title, priority="Medium"):
    """Return a new task dictionary."""
    return {
        "title": title,
        "priority": priority,
        "done": False,
        "created": date.today().isoformat(),
    }


def add_task(tasks, title, priority="Medium"):
    """Add a task to the list. Return True if added, False if the title is empty."""
    title = title.strip()
    if not title:
        return False
    tasks.append(create_task(title, priority))
    return True


def is_valid_number(tasks, number):
    """Return True if number matches a task in the list (numbers start at 1)."""
    return 1 <= number <= len(tasks)


def mark_completed(tasks, number):
    """Mark a task as done. Return True if it worked."""
    if not is_valid_number(tasks, number):
        return False
    tasks[number - 1]["done"] = True
    return True


def edit_task(tasks, number, new_title):
    """Change a task's title. Return True if it worked."""
    new_title = new_title.strip()
    if not is_valid_number(tasks, number) or not new_title:
        return False
    tasks[number - 1]["title"] = new_title
    return True


def delete_task(tasks, number):
    """Remove a task and return it, or return None if the number is invalid."""
    if not is_valid_number(tasks, number):
        return None
    return tasks.pop(number - 1)


def clear_completed(tasks):
    """Remove all completed tasks. Return how many were removed."""
    remaining = [task for task in tasks if not task["done"]]
    removed = len(tasks) - len(remaining)
    tasks[:] = remaining
    return removed


def count_tasks(tasks):
    """Return (total, completed, pending) counts."""
    completed = sum(1 for task in tasks if task["done"])
    return len(tasks), completed, len(tasks) - completed


def format_task(number, task):
    """Return one task as a line of text, e.g. '1. [x] Buy milk (High)'."""
    mark = "x" if task["done"] else " "
    return f"{number}. [{mark}] {task['title']} ({task['priority']}) - added {task['created']}"
