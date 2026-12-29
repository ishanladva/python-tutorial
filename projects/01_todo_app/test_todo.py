import json

import pytest

from tools.loader import load

todo = load(__file__, learner="todo.py", solution="solutions/todo.py")


def make_tasks():
    return [
        {"title": "Buy milk", "done": True},
        {"title": "Walk the dog", "done": False},
        {"title": "Read a book", "done": False},
    ]


@pytest.fixture
def path(tmp_path):
    return tmp_path / "tasks.json"


# ---------- load_tasks and save_tasks ----------


def test_load_tasks_missing_file(path):
    assert todo.load_tasks(path) == []


def test_save_then_load(path):
    tasks = make_tasks()
    todo.save_tasks(path, tasks)
    assert todo.load_tasks(path) == tasks


def test_save_tasks_writes_json(path):
    todo.save_tasks(path, [{"title": "A", "done": False}])
    assert json.loads(path.read_text(encoding="utf-8")) == [
        {"title": "A", "done": False}
    ]


def test_save_tasks_empty_list(path):
    todo.save_tasks(path, [])
    assert todo.load_tasks(path) == []


# ---------- add_task ----------


def test_add_task():
    tasks = []
    task = todo.add_task(tasks, "Buy milk")
    assert task == {"title": "Buy milk", "done": False}
    assert tasks == [{"title": "Buy milk", "done": False}]


def test_add_task_strips_spaces():
    tasks = []
    todo.add_task(tasks, "   Buy milk  ")
    assert tasks[0]["title"] == "Buy milk"


def test_add_task_appends_to_end():
    tasks = make_tasks()
    todo.add_task(tasks, "New")
    assert len(tasks) == 4
    assert tasks[-1]["title"] == "New"


@pytest.mark.parametrize("title", ["", "   "])
def test_add_task_empty_title(title):
    tasks = []
    with pytest.raises(ValueError, match="empty"):
        todo.add_task(tasks, title)
    assert tasks == []


# ---------- complete_task ----------


def test_complete_task():
    tasks = make_tasks()
    task = todo.complete_task(tasks, 2)
    assert task["title"] == "Walk the dog"
    assert tasks[1]["done"] is True


def test_complete_task_already_done():
    tasks = make_tasks()
    task = todo.complete_task(tasks, 1)
    assert task == {"title": "Buy milk", "done": True}
    assert tasks[0]["done"] is True


@pytest.mark.parametrize("number", [0, -1, 4, 100])
def test_complete_task_bad_number(number):
    with pytest.raises(IndexError, match=f"there is no task {number}"):
        todo.complete_task(make_tasks(), number)


# ---------- delete_task ----------


def test_delete_task():
    tasks = make_tasks()
    task = todo.delete_task(tasks, 1)
    assert task["title"] == "Buy milk"
    assert [t["title"] for t in tasks] == ["Walk the dog", "Read a book"]


def test_delete_last_task():
    tasks = make_tasks()
    todo.delete_task(tasks, 3)
    assert len(tasks) == 2


@pytest.mark.parametrize("number", [0, -1, 4])
def test_delete_task_bad_number(number):
    tasks = make_tasks()
    with pytest.raises(IndexError):
        todo.delete_task(tasks, number)
    assert tasks == make_tasks()


def test_delete_task_empty_list():
    with pytest.raises(IndexError):
        todo.delete_task([], 1)


# ---------- remove_done ----------


def test_remove_done():
    tasks = make_tasks()
    remaining = todo.remove_done(tasks)
    assert [t["title"] for t in remaining] == ["Walk the dog", "Read a book"]


def test_remove_done_does_not_change_input():
    tasks = make_tasks()
    assert len(todo.remove_done(tasks)) == 2
    assert tasks == make_tasks()


def test_remove_done_empty():
    assert todo.remove_done([]) == []


# ---------- format_tasks ----------


def test_format_tasks():
    assert todo.format_tasks(make_tasks()) == (
        "1. [x] Buy milk\n2. [ ] Walk the dog\n3. [ ] Read a book"
    )


def test_format_tasks_empty():
    assert todo.format_tasks([]) == "No tasks yet."


def test_format_tasks_single():
    assert todo.format_tasks([{"title": "A", "done": False}]) == "1. [ ] A"


# ---------- run ----------


@pytest.mark.parametrize("args", [[], ["help"]])
def test_run_help(path, args):
    assert todo.run(args, path) == todo.USAGE


def test_run_add_and_list(path):
    assert todo.run(["add", "Buy", "milk"], path) == "Added task 1: Buy milk"
    assert todo.run(["add", "Walk"], path) == "Added task 2: Walk"
    assert todo.run(["list"], path) == "1. [ ] Buy milk\n2. [ ] Walk"


def test_run_add_saves_file(path):
    todo.run(["add", "Buy", "milk"], path)
    assert todo.load_tasks(path) == [{"title": "Buy milk", "done": False}]


def test_run_list_empty(path):
    assert todo.run(["list"], path) == "No tasks yet."


def test_run_list_does_not_create_file(path):
    assert todo.run(["list"], path) == "No tasks yet."
    assert not path.exists()


def test_run_done(path):
    todo.save_tasks(path, make_tasks())
    assert todo.run(["done", "2"], path) == "Completed task 2: Walk the dog"
    assert todo.load_tasks(path)[1]["done"] is True


def test_run_delete(path):
    todo.save_tasks(path, make_tasks())
    assert todo.run(["delete", "1"], path) == "Deleted task 1: Buy milk"
    assert len(todo.load_tasks(path)) == 2


def test_run_clear(path):
    tasks = make_tasks()
    tasks[2]["done"] = True
    todo.save_tasks(path, tasks)
    assert todo.run(["clear"], path) == "Removed 2 completed task(s)."
    assert todo.load_tasks(path) == [{"title": "Walk the dog", "done": False}]


def test_run_clear_nothing_done(path):
    todo.save_tasks(path, [{"title": "A", "done": False}])
    assert todo.run(["clear"], path) == "Removed 0 completed task(s)."


def test_run_unknown_command(path):
    result = todo.run(["fly"], path)
    assert result.startswith("Unknown command: fly\n")
    assert result.endswith(todo.USAGE)


@pytest.mark.parametrize(
    ("args", "message"),
    [
        (["add"], "empty"),
        (["add", " "], "empty"),
        (["done"], "please give a task number"),
        (["delete"], "please give a task number"),
        (["done", "abc"], "task number must be a whole number"),
        (["done", "1.5"], "task number must be a whole number"),
        (["done", "9"], "there is no task 9"),
        (["delete", "0"], "there is no task 0"),
    ],
)
def test_run_errors(path, args, message):
    todo.save_tasks(path, make_tasks())
    result = todo.run(args, path)
    assert result.startswith("Error: ")
    assert message in result
    assert todo.load_tasks(path) == make_tasks()


def test_full_session(path):
    todo.run(["add", "Buy", "milk"], path)
    todo.run(["add", "Walk", "the", "dog"], path)
    todo.run(["done", "1"], path)
    assert todo.run(["list"], path) == "1. [x] Buy milk\n2. [ ] Walk the dog"
    todo.run(["clear"], path)
    assert todo.run(["delete", "1"], path) == "Deleted task 1: Walk the dog"
    assert todo.run(["list"], path) == "No tasks yet."
