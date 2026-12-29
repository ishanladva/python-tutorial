# 10 Files

## What it is

A **file** stores data on disk, so it is still there after your program
ends. This topic shows how to:

- read and write text files,
- work with file paths using `pathlib`,
- read and write **CSV** files (tables, like a spreadsheet),
- read and write **JSON** files (structured data, like nested dictionaries).

## Why it matters

Programs need to save settings, load data, write reports and share
information with other programs. Files are the simplest way to do all of
this.

## Importing tools

Some tools are not loaded by default. You load them with `import`. You will
learn all about modules in topic 11. For now, these lines are enough:

```python
import csv
import json
from pathlib import Path
```

## Opening a file with `with`

`open()` opens a file. The `with` statement closes the file for you when the
block ends, even if an error happens. Always use `with`.

```python
with open("notes.txt", "w", encoding="utf-8") as file:
    file.write("First line\n")
    file.write("Second line\n")
```

The second argument is the **mode**:

| Mode | Meaning |
|---|---|
| `"r"` | read (the default). The file must exist. |
| `"w"` | write. Creates the file, or **empties** it if it exists. |
| `"a"` | append. Adds to the end of the file. |
| `"x"` | create. Fails if the file already exists. |

Always pass `encoding="utf-8"`. Without it, the result depends on the
computer, and text with accents or emoji may break.

## Reading a text file

```python
with open("notes.txt", encoding="utf-8") as file:
    content = file.read()  # the whole file as one string
print(content)
```

To handle one line at a time, loop over the file. This works well for big
files, because Python does not load everything at once:

```python
with open("notes.txt", encoding="utf-8") as file:
    for line in file:
        print(line.strip())  # strip() removes the "\n" at the end
```

`write()` does not add a new line for you. Add `"\n"` yourself.

## Paths with `pathlib`

A **path** is the location of a file, such as `data/report.txt`. The
`Path` class from `pathlib` makes paths easy and works on every operating
system.

```python
from pathlib import Path

folder = Path("data")
file_path = folder / "report.txt"   # use / to join parts
print(file_path.name)    # report.txt
print(file_path.stem)    # report
print(file_path.suffix)  # .txt
print(file_path.parent)  # data
```

Useful `Path` methods:

| Method | What it does |
|---|---|
| `path.exists()` | `True` if the file or folder exists |
| `path.is_file()`, `path.is_dir()` | check what it is |
| `path.read_text(encoding="utf-8")` | read the whole file |
| `path.write_text(text, encoding="utf-8")` | write the whole file |
| `path.mkdir(parents=True, exist_ok=True)` | create a folder |
| `path.glob("*.txt")` | find matching files |
| `path.unlink()` | delete a file |

`open()` accepts a `Path` as well as a string.

### Relative and absolute paths

A **relative path** like `"notes.txt"` starts from the **current working
directory**: the folder your terminal is in when you run the script. An
**absolute path** starts from the root, such as `C:/Users/ana/notes.txt`.

To find files next to your script, no matter where you run it from, use
`__file__`. It holds the path of the current script:

```python
HERE = Path(__file__).parent
data_file = HERE / "data.txt"
```

## CSV files

**CSV** means "comma-separated values". Each line is a row, and commas
separate the columns. The first row is often a **header** with column
names.

```text
name,age
Ana,30
Ben,25
```

Always open CSV files with `newline=""`. The `csv` module handles new lines
itself.

### Reading

`csv.DictReader` turns each row into a dictionary, using the header for the
keys. All values are strings.

```python
import csv

with open("people.csv", encoding="utf-8", newline="") as file:
    for row in csv.DictReader(file):
        print(row["name"], int(row["age"]))
```

### Writing

```python
people = [{"name": "Ana", "age": 30}, {"name": "Ben", "age": 25}]
with open("people.csv", "w", encoding="utf-8", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=["name", "age"])
    writer.writeheader()
    writer.writerows(people)
```

There are also `csv.reader` and `csv.writer`, which use lists instead of
dictionaries.

## JSON files

**JSON** ("JavaScript Object Notation") is a text format for structured
data. It is used by most web APIs. JSON maps to Python like this:

| JSON | Python |
|---|---|
| object `{}` | `dict` |
| array `[]` | `list` |
| string | `str` |
| number | `int` or `float` |
| `true` / `false` | `True` / `False` |
| `null` | `None` |

```python
import json

data = {"name": "Ana", "skills": ["Python", "SQL"], "active": True}

with open("user.json", "w", encoding="utf-8") as file:
    json.dump(data, file, indent=2)   # write

with open("user.json", encoding="utf-8") as file:
    loaded = json.load(file)          # read
print(loaded["skills"])  # ['Python', 'SQL']
```

`json.dumps()` and `json.loads()` (with an `s` for "string") work with
strings instead of files.

## Handling file errors

Reading a file that does not exist raises `FileNotFoundError`. A broken JSON
file raises `json.JSONDecodeError`. Handle them with `try` / `except`
(topic 09):

```python
try:
    with open("settings.json", encoding="utf-8") as file:
        settings = json.load(file)
except FileNotFoundError:
    settings = {}
```

## Common mistakes

- **Forgetting `with`.** Files that are not closed can lose data. Use `with`.
- **Opening with `"w"` by mistake.** It erases the file. Use `"a"` to add.
- **Forgetting `encoding="utf-8"`.** Text may look wrong on other computers.
- **Forgetting `newline=""` for CSV files.** You get empty lines between rows
  on Windows.
- **Forgetting that CSV values are strings.** Convert them: `int(row["age"])`.
- **Relative paths from the wrong folder.** Use `Path(__file__).parent` to
  find files next to your script.

## Best practices

- Use `pathlib.Path` for paths and `/` to join them.
- Always use `with` and `encoding="utf-8"`.
- Use JSON for structured data and CSV for simple tables.
- Never store passwords or API keys in files that you commit to git.
- Handle `FileNotFoundError` when a missing file is normal (for example, a
  first run with no saved data yet).

## Exercises

Open [exercises.py](exercises.py). Check your work with:

```bash
pytest 01_beginner/10_files
```

The tests create files in a temporary folder, so your own files are safe.

## Interview questions

1. **Why should you use `with` to open files?**
   `with` closes the file automatically when the block ends, even if an
   exception happens. This prevents data loss and resource leaks.

2. **What is the difference between modes `"w"` and `"a"`?**
   `"w"` empties the file before writing. `"a"` keeps the content and adds
   new data at the end.

3. **What is the difference between `json.load()` and `json.loads()`?**
   `json.load()` reads from a file object. `json.loads()` reads from a
   string.

4. **Why use `pathlib` instead of string paths?**
   `Path` objects join paths with `/`, work the same on every operating
   system and have helpful methods like `exists()`, `read_text()` and
   `glob()`.

5. **How do you read a very large file without running out of memory?**
   Loop over the file object line by line (`for line in file:`) instead of
   calling `read()`.

## Summary

- Use `with open(path, mode, encoding="utf-8") as file:` to read and write.
- Modes: `"r"` read, `"w"` write (erases), `"a"` append, `"x"` create.
- `pathlib.Path` builds paths with `/` and has many helpful methods.
- `csv.DictReader` and `csv.DictWriter` handle tables. Use `newline=""`.
- `json.dump()` and `json.load()` save and load structured data.
