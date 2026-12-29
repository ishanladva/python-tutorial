"""A command-line to-do app (official solution).

Usage examples:
    python todo.py add Buy milk
    python todo.py list
    python todo.py done 1
"""

import json
import sys
from pathlib import Path

DEFAULT_FILE = Path("tasks.json")

USAGE = """Usage: python todo.py <command> [arguments]

Commands:
  add <title>      Add a new task
  list             Show all tasks
  done <number>    Mark a task as completed
  delete <number>  Delete a task
  clear            Delete all completed tasks
  help             Show this message"""


def load_tasks(path):
    """Load the task list from a JSON file, or return [] if it is missing."""
    try:
        with open(path, encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        # First run: no file yet, so no tasks yet.
        return []


def save_tasks(path, tasks):
    """Save the task list to a JSON file, indented by 2 spaces."""
    with open(path, "w", encoding="utf-8") as file:
        json.dump(tasks, file, indent=2)


def add_task(tasks, title):
    """Add a new task to the end of the list and return it."""
    title = title.strip()
    if not title:
        raise ValueError("task title cannot be empty")
    task = {"title": title, "done": False}
    tasks.append(task)
    return task


def get_index(tasks, number):
    """Turn a 1-based task number into a list index, or raise IndexError."""
    # Check the range ourselves: tasks[-1] would not fail, but -1 is not a
    # valid task number.
    if number < 1 or number > len(tasks):
        raise IndexError(f"there is no task {number}")
    return number - 1


def complete_task(tasks, number):
    """Mark a task as done and return it."""
    task = tasks[get_index(tasks, number)]
    task["done"] = True
    return task


def delete_task(tasks, number):
    """Remove a task from the list and return it."""
    return tasks.pop(get_index(tasks, number))


def remove_done(tasks):
    """Return a new list that contains only the tasks that are not done."""
    remaining = []
    for task in tasks:
        if not task["done"]:
            remaining.append(task)
    return remaining


def format_tasks(tasks):
    """Turn the task list into text, one task per line."""
    if not tasks:
        return "No tasks yet."
    lines = []
    for number, task in enumerate(tasks, start=1):
        mark = "x" if task["done"] else " "
        lines.append(f"{number}. [{mark}] {task['title']}")
    return "\n".join(lines)


def parse_number(args):
    """Return the task number from args[1], or raise ValueError."""
    if len(args) < 2:
        raise ValueError("please give a task number")
    try:
        number = int(args[1])
    except ValueError:
        number = None
    # Raise outside the except block, so the error message stays simple.
    if number is None:
        raise ValueError("task number must be a whole number")
    return number


def run(args, path):
    """Run one command and return the message to show the user."""
    if not args or args[0] == "help":
        return USAGE

    command = args[0]
    tasks = load_tasks(path)
    try:
        match command:
            case "add":
                task = add_task(tasks, " ".join(args[1:]))
                message = f"Added task {len(tasks)}: {task['title']}"
            case "list":
                # Nothing changes, so there is no need to save.
                return format_tasks(tasks)
            case "done":
                number = parse_number(args)
                task = complete_task(tasks, number)
                message = f"Completed task {number}: {task['title']}"
            case "delete":
                number = parse_number(args)
                task = delete_task(tasks, number)
                message = f"Deleted task {number}: {task['title']}"
            case "clear":
                remaining = remove_done(tasks)
                removed = len(tasks) - len(remaining)
                tasks = remaining
                message = f"Removed {removed} completed task(s)."
            case _:
                return f"Unknown command: {command}\n{USAGE}"
    except (ValueError, IndexError) as error:
        return f"Error: {error}"

    save_tasks(path, tasks)
    return message


def main():
    """Read the command-line arguments, run the command and print the result."""
    print(run(sys.argv[1:], DEFAULT_FILE))


if __name__ == "__main__":
    main()
