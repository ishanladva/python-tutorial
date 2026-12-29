# 01 Setup

## What it is

Before you write Python, you need three things:

1. **Python**: the program that reads and runs your code. This program is
   called the **interpreter**.
2. **An editor**: a program where you type your code.
3. **A terminal**: a window where you type commands. On Windows it is called
   PowerShell or Command Prompt. On macOS and Linux it is called Terminal.

## Why it matters

A good setup saves time. You can write code, run it and see the result in a
few seconds.

## Step 1: Install Python

1. Go to [python.org/downloads](https://www.python.org/downloads/).
2. Download Python 3.12 or newer.
3. Run the installer.
   - **Windows:** tick **"Add python.exe to PATH"** before you click
     *Install Now*.
   - **macOS:** run the `.pkg` installer.
   - **Linux:** Python is often installed already. If not, use your package
     manager, for example `sudo apt install python3`.

Check that it works. Open a terminal and type:

```bash
python --version
```

You should see something like `Python 3.12.4`. On macOS and Linux you may
need to type `python3` instead of `python`.

## Step 2: Install an editor

Any text editor works. Popular free choices are:

- [Visual Studio Code](https://code.visualstudio.com/) with the Python
  extension
- [PyCharm Community Edition](https://www.jetbrains.com/pycharm/)
- [Thonny](https://thonny.org/), made for beginners

## Step 3: Use the interactive shell

The **interactive shell** (also called the **REPL**) runs one line at a time.
Type `python` in a terminal. You will see `>>>`. Now type:

```python
>>> print("Hello!")
Hello!
```

Type `exit()` and press Enter to leave.

## Step 4: Write and run a script

A **script** is a file of Python code. Its name ends with `.py`.

Create a file called `hello.py` with this line:

```python
print("Hello, World!")
```

Open a terminal in the same folder and run it:

```bash
python hello.py
```

Output:

```text
Hello, World!
```

## Step 5: Learn `print` and comments

`print()` shows a value on the screen. Text must be inside quotes. Text in
quotes is called a **string**.

```python
print("I am learning Python.")
print('Single quotes work too.')
print(42)
```

A **comment** starts with `#`. Python ignores it. Comments are notes for
people.

```python
# This line is a comment.
print("This line runs.")  # A comment can also go at the end of a line.
```

## Step 6: Special characters in strings

Some characters need a backslash `\` in front of them. This is called an
**escape sequence**.

| You type | You get |
|---|---|
| `\n` | a new line |
| `\t` | a tab |
| `\"` | a double quote inside double quotes |
| `\\` | one backslash |

```python
print("Line one\nLine two")
print("She said \"hi\"")
print('She said "hi"')  # Easier: use the other kind of quotes.
print("C:\\Users")
```

Output:

```text
Line one
Line two
She said "hi"
She said "hi"
C:\Users
```

## How the exercises work

Every topic has an `exercises.py` file. Each question looks like this:

```python
def hello_world():
    """Return the text Hello, World!

    Sample: hello_world() -> "Hello, World!"
    """
    # Write your code here.
    pass
```

You will learn all about `def` in topic 08. For now, remember three rules:

1. The text in triple quotes `"""..."""` is the question.
2. Replace `pass` with your code. Keep the indentation (4 spaces).
3. Use `return` to give back the answer. For example: `return "Hello, World!"`.

Then run the tests from the repository folder:

```bash
pytest 01_beginner/01_setup
```

A green `passed` means your answer is correct. A red `failed` shows what the
test expected and what your code gave back.

## Common mistakes

- **Forgetting quotes.** `print(Hello)` fails. Use `print("Hello")`.
- **Mixing quotes.** `print("Hello')` fails. Start and end with the same
  quote.
- **Wrong folder.** `python hello.py` only works in the folder that contains
  `hello.py`. Use `cd` to move to the right folder.
- **Typing a command in the shell.** `python hello.py` is a terminal
  command, not Python code. Do not type it after `>>>`.
- **Python not found on Windows.** Re-run the installer and tick
  "Add python.exe to PATH".

## Best practices

- Use Python 3.12 or newer.
- Name files in lowercase with underscores, for example `my_script.py`.
- Keep one project in one folder.
- Write comments that explain *why*, not *what*.

## Exercises

Open [exercises.py](exercises.py). There are 3 easy, 3 medium and 2 hard
questions. Check your work with:

```bash
pytest 01_beginner/01_setup
```

## Interview questions

1. **What is the Python interpreter?**
   It is the program that reads Python code and runs it line by line.

2. **What is the difference between the REPL and a script?**
   The REPL runs one line at a time and shows each result at once. A script
   is a `.py` file that runs from top to bottom when you call
   `python file.py`.

3. **How do you check which Python version you have?**
   Run `python --version` (or `python3 --version`) in a terminal.

4. **What does `#` do in Python?**
   It starts a comment. Python ignores everything after `#` on that line.

5. **What does `\n` mean inside a string?**
   It is an escape sequence for a new line.

## Summary

- Install Python 3.12+, an editor and use a terminal.
- The REPL (`>>>`) is good for quick tests. Scripts (`.py` files) are for
  real programs.
- `print()` shows values. Strings go inside quotes.
- `#` starts a comment.
- Escape sequences like `\n`, `\"` and `\\` add special characters.
