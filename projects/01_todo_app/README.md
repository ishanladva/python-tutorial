# Project 1: Command-Line To-Do App

Build a to-do list that runs in the terminal and saves your tasks to a file.
This project uses everything from the Beginner level: variables, conditions,
loops, strings, collections, functions, errors and files.

## What you will build

```text
$ python todo.py add Buy milk
Added task 1: Buy milk

$ python todo.py add Walk the dog
Added task 2: Walk the dog

$ python todo.py done 1
Completed task 1: Buy milk

$ python todo.py list
1. [x] Buy milk
2. [ ] Walk the dog

$ python todo.py clear
Removed 1 completed task(s).

$ python todo.py delete 1
Deleted task 1: Walk the dog

$ python todo.py list
No tasks yet.
```

The tasks are saved in `tasks.json` in the folder where you run the
command, so they are still there next time.

## Commands

| Command | What it does |
|---|---|
| `add <title>` | Add a new task |
| `list` | Show all tasks |
| `done <number>` | Mark a task as completed |
| `delete <number>` | Delete a task |
| `clear` | Delete all completed tasks |
| `help` | Show the usage text |

Task numbers start at 1, as people count, not at 0.

## Two new ideas

### Command-line arguments

When you run `python todo.py add Buy milk`, Python stores the words in a
list called `sys.argv`:

```python
["todo.py", "add", "Buy", "milk"]
```

The first item is the script name. `sys.argv[1:]` gives the rest:
`["add", "Buy", "milk"]`. These words are called **command-line
arguments**.

### `if __name__ == "__main__":`

Every Python file has a variable called `__name__`. When you run the file
directly, `__name__` is `"__main__"`. When another file (such as a test)
imports it, `__name__` is the module's name.

```python
if __name__ == "__main__":
    main()
```

This means "only call `main()` when someone runs this file directly". The
tests can then import your functions without starting the app.

## Data format

Each task is a dictionary. The task list is a list of these dictionaries:

```python
[
    {"title": "Buy milk", "done": True},
    {"title": "Walk the dog", "done": False},
]
```

`tasks.json` stores exactly this list in JSON format.

## Steps

Open [todo.py](todo.py). The `main()` function is ready. Complete the other
functions in this order, and run the tests after each one:

```bash
pytest projects/01_todo_app
```

1. **`load_tasks(path)`** and **`save_tasks(path, tasks)`**: read and write
   the JSON file. A missing file means "no tasks yet".
2. **`add_task(tasks, title)`**: add a new task. Reject empty titles.
3. **`format_tasks(tasks)`**: turn the list into the text shown by `list`.
4. **`complete_task(tasks, number)`** and **`delete_task(tasks, number)`**:
   use 1-based numbers and reject numbers that do not exist.
5. **`remove_done(tasks)`**: return a new list without the completed tasks.
6. **`run(args, path)`**: read the command, call the right function, save
   the tasks and return the message to show.

## Rules

- Functions that change tasks should not print. They return values or raise
  errors. Only `main()` prints. This makes the code easy to test.
- Raise `ValueError` for bad input such as an empty title, and `IndexError`
  for a task number that does not exist.
- `run()` catches these errors and returns a message that starts with
  `"Error: "`, so the app never crashes with a traceback.

## Try it

```bash
cd projects/01_todo_app
python todo.py help
python todo.py add Learn Python
python todo.py list
```

To try the official solution instead, run `python solutions/todo.py ...`.

## Stretch goals

When all tests pass, try one of these:

- Add an `undo <number>` command that marks a task as not done.
- Add a priority (`high`, `normal`, `low`) and sort the list by it.
- Add a due date and show overdue tasks first.
- Add an `edit <number> <new title>` command.

Write a test for each new feature first.

## What you practised

- Lists of dictionaries as a simple data model
- Reading and writing JSON files with `pathlib`
- Raising and catching exceptions
- Splitting a program into small, testable functions
- Reading command-line arguments
