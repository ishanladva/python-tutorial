"""Solutions for topic 10: Files.

Try the exercises yourself before you read these.
"""

import csv
import json

# ---------- Easy ----------


def save_text(path, text):
    """Write text to a file, replacing any old content."""
    # Mode "w" empties the file first.
    with open(path, "w", encoding="utf-8") as file:
        file.write(text)


def load_text(path):
    """Read a whole text file."""
    with open(path, encoding="utf-8") as file:
        return file.read()


def count_lines(path):
    """Count the lines in a text file."""
    # Looping over a file gives one line at a time.
    count = 0
    with open(path, encoding="utf-8") as file:
        for _ in file:
            count += 1
    return count


# ---------- Medium ----------


def append_line(path, line):
    """Add one line to the end of a file."""
    # Mode "a" creates the file if needed and keeps old content.
    with open(path, "a", encoding="utf-8") as file:
        file.write(line + "\n")


def save_json(path, data):
    """Save data to a JSON file, indented by 2 spaces."""
    with open(path, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=2)


def load_json(path):
    """Load data from a JSON file, or return {} if it does not exist."""
    try:
        with open(path, encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        return {}


# ---------- Hard ----------


def read_csv_rows(path):
    """Read a CSV file with a header row into a list of dictionaries."""
    rows = []
    with open(path, encoding="utf-8", newline="") as file:
        for row in csv.DictReader(file):
            rows.append(row)
    return rows


def total_by_category(path):
    """Add up the amounts in a CSV file of expenses, per category."""
    totals = {}
    for row in read_csv_rows(path):
        try:
            amount = float(row["amount"])
        except ValueError:
            continue  # skip rows with a bad amount
        category = row["category"]
        totals[category] = totals.get(category, 0.0) + amount
    # Round at the end, so small float errors do not add up.
    for category in totals:
        totals[category] = round(totals[category], 2)
    return totals
