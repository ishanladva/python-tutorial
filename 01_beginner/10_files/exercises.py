"""Exercises for topic 10: Files.

Replace each "pass" with your answer, then run:
    pytest 01_beginner/10_files

Every "path" can be a string or a pathlib.Path. open() accepts both.
Always use encoding="utf-8".
"""

import csv  # noqa: F401 (you will need it below)
import json  # noqa: F401 (you will need it below)

# ---------- Easy ----------


def save_text(path, text):
    """Write text to a file. Replace anything that is already there.

    Input: a path and a string.
    Output: None. The file contains exactly the text.
    Sample: save_text("hello.txt", "Hi") creates a file that contains "Hi".
    """
    # Write your code here.
    pass


def load_text(path):
    """Read a whole text file.

    Input: the path of a file that exists.
    Output: the content of the file as a string.
    Sample: load_text("hello.txt") -> "Hi"
    """
    # Write your code here.
    pass


def count_lines(path):
    """Count the lines in a text file.

    Input: the path of a file that exists.
    Output: the number of lines. An empty file has 0 lines.
    Sample: for a file with "a\\nb\\nc\\n", count_lines(path) -> 3
    """
    # Write your code here.
    pass


# ---------- Medium ----------


def append_line(path, line):
    """Add one line to the end of a file. Create the file if it is missing.

    Input: a path and a string without a new line.
    Output: None. The file ends with the line followed by "\\n".
    Sample: append_line("log.txt", "started") adds "started\\n".
    """
    # Write your code here.
    pass


def save_json(path, data):
    """Save data to a JSON file, indented by 2 spaces.

    Input: a path and data made of dicts, lists, strings, numbers,
    booleans and None.
    Output: None.
    Sample: save_json("user.json", {"name": "Ana"})
    """
    # Write your code here.
    pass


def load_json(path):
    """Load data from a JSON file.

    Input: a path.
    Output: the data from the file, or an empty dict {} if the file does
    not exist.
    Sample: load_json("missing.json") -> {}
    """
    # Write your code here.
    pass


# ---------- Hard ----------


def read_csv_rows(path):
    """Read a CSV file with a header row into a list of dictionaries.

    Input: the path of a CSV file. The first line holds the column names.
    Output: a list with one dict per row. Keys are column names, values
    are strings. A file with only a header gives [].
    Sample: for a file with "name,age\\nAna,30\\n":
        read_csv_rows(path) -> [{"name": "Ana", "age": "30"}]
    """
    # Write your code here.
    pass


def total_by_category(path):
    """Add up the amounts in a CSV file of expenses, per category.

    The file has the columns "category" and "amount" (and maybe others).
    Skip rows where the amount is not a valid number.

    Input: the path of a CSV file.
    Output: a dict that maps each category to its total as a float,
    rounded to 2 decimal places.
    Sample: for a file with
        category,amount
        food,10.50
        travel,20
        food,4.25
    total_by_category(path) -> {"food": 14.75, "travel": 20.0}
    """
    # Write your code here.
    pass
