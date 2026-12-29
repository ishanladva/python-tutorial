# Solutions for topic 01: Setup.
# Try the exercises yourself before you read these.


# ---------- Easy ----------


def hello_world():
    # "return" gives the string back to the code that called the function.
    return "Hello, World!"


def run_command():
    # The command is "python" followed by the file name.
    return "python hello.py"


def file_extension():
    # The extension includes the dot.
    return ".py"


# ---------- Medium ----------


def two_lines():
    # \n is the escape sequence for a new line.
    return "Line one\nLine two"


def quote_text():
    # Single quotes on the outside let us use double quotes inside.
    # "She said \"hi\"" also works.
    return 'She said "hi"'


def comment_line():
    # A comment is "#" followed by a space and the text.
    return "# My first program"


# ---------- Hard ----------


def windows_path():
    # Each \\ in the code becomes one backslash in the string.
    return "C:\\Users\\me"


def ascii_box():
    # Join the three lines with \n. There is no \n after the last line.
    return "+---+\n| P |\n+---+"
