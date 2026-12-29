"""A command-line to-do app.

Usage examples:
    python todo.py add Buy milk
    python todo.py list
    python todo.py done 1

Complete the functions marked "Write your code here", then run:
    pytest projects/01_todo_app
"""

import json  # noqa: F401 (you will need it below)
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
    """Load the task list from a JSON file.

    Input: the path of the JSON file.
    Output: the list of task dictionaries, or [] if the file does not exist.
    """
    # Write your code here.
    pass


def save_tasks(path, tasks):
    """Save the task list to a JSON file, indented by 2 spaces.

    Input: the path of the JSON file and the list of tasks.
    Output: None.
    """
    # Write your code here.
    pass


def add_task(tasks, title):
    """Add a new task to the end of the list.

    Remove spaces at both ends of the title first. Raise
    ValueError("task title cannot be empty") if nothing is left.

    Input: the list of tasks and a title.
    Output: the new task, a dict like {"title": "Buy milk", "done": False}.
    """
    # Write your code here.
    pass


def complete_task(tasks, number):
    """Mark a task as done.

    Raise IndexError(f"there is no task {number}") if the number does not
    exist. Numbers start at 1.

    Input: the list of tasks and a task number.
    Output: the task that was completed.
    """
    # Write your code here.
    pass


def delete_task(tasks, number):
    """Remove a task from the list.

    Raise IndexError(f"there is no task {number}") if the number does not
    exist. Numbers start at 1.

    Input: the list of tasks and a task number.
    Output: the task that was removed.
    """
    # Write your code here.
    pass


def remove_done(tasks):
    """Return a new list that contains only the tasks that are not done.

    Input: the list of tasks.
    Output: a new list. The input list must not change.
    """
    # Write your code here.
    pass


def format_tasks(tasks):
    """Turn the task list into text, one task per line.

    Each line looks like "1. [ ] Buy milk" or "2. [x] Walk the dog".
    Lines are separated by "\\n", with no new line at the end.

    Input: the list of tasks.
    Output: the text, or "No tasks yet." if the list is empty.
    """
    # Write your code here.
    pass


def run(args, path):
    """Run one command and return the message to show the user.

    Load the tasks from path, run the command and save the tasks again if
    they changed.

    args is the list of command-line words, for example ["add", "Buy",
    "milk"] or ["done", "2"]. Return:

    - []  or ["help"]       -> USAGE
    - ["add", word, ...]    -> "Added task <n>: <title>"
                               (join the words with spaces)
    - ["list"]              -> format_tasks(tasks)
    - ["done", "<n>"]       -> "Completed task <n>: <title>"
    - ["delete", "<n>"]     -> "Deleted task <n>: <title>"
    - ["clear"]             -> "Removed <count> completed task(s)."
    - anything else         -> "Unknown command: <word>\\n" + USAGE

    If a ValueError or IndexError happens (empty title, missing or invalid
    number, number that does not exist), return "Error: <message>".
    For a missing number, use the message "please give a task number".
    For a number that is not a whole number, use
    "task number must be a whole number".
    """
    # Write your code here.
    pass


def main():
    """Read the command-line arguments, run the command and print the result."""
    print(run(sys.argv[1:], DEFAULT_FILE))


if __name__ == "__main__":
    main()
