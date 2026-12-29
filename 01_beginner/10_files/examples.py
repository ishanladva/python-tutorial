"""Examples for topic 10: Files.

Run this file with: python examples.py

All files are created in an "output" folder next to this script. Git
ignores that folder, so you can delete it at any time.
"""

import csv
import json
from pathlib import Path

# ---------- Paths ----------

HERE = Path(__file__).parent
OUTPUT = HERE / "output"
OUTPUT.mkdir(exist_ok=True)

notes_path = OUTPUT / "notes.txt"
print("Name:", notes_path.name)
print("Stem:", notes_path.stem)
print("Suffix:", notes_path.suffix)
print("Parent folder:", notes_path.parent.name)

# ---------- Writing and reading text ----------

with open(notes_path, "w", encoding="utf-8") as file:
    file.write("First line\n")
    file.write("Second line\n")

with open(notes_path, "a", encoding="utf-8") as file:
    file.write("Added later\n")

with open(notes_path, encoding="utf-8") as file:
    content = file.read()
print("Whole file:")
print(content)

with open(notes_path, encoding="utf-8") as file:
    for number, line in enumerate(file, start=1):
        print(number, line.strip())

# Path has shortcuts for small files.
greeting_path = OUTPUT / "greeting.txt"
greeting_path.write_text("Hello from pathlib!\n", encoding="utf-8")
print(greeting_path.read_text(encoding="utf-8").strip())

# Find files with glob().
text_files = []
for path in OUTPUT.glob("*.txt"):
    text_files.append(path.name)
print("Text files:", sorted(text_files))

# ---------- CSV ----------

people = [
    {"name": "Ana", "age": 30, "city": "Rome"},
    {"name": "Ben", "age": 25, "city": "Oslo"},
    {"name": "Cleo", "age": 41, "city": "Lima"},
]
csv_path = OUTPUT / "people.csv"

with open(csv_path, "w", encoding="utf-8", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=["name", "age", "city"])
    writer.writeheader()
    writer.writerows(people)

print("CSV file:")
print(csv_path.read_text(encoding="utf-8"))

total_age = 0
with open(csv_path, encoding="utf-8", newline="") as file:
    for row in csv.DictReader(file):
        # Every value from a CSV file is a string.
        total_age += int(row["age"])
print("Total age:", total_age)

# ---------- JSON ----------

user = {"name": "Ana", "skills": ["Python", "SQL"], "active": True, "boss": None}
json_path = OUTPUT / "user.json"

with open(json_path, "w", encoding="utf-8") as file:
    json.dump(user, file, indent=2)

print("JSON file:")
print(json_path.read_text(encoding="utf-8"))

with open(json_path, encoding="utf-8") as file:
    loaded = json.load(file)
print("Skills:", loaded["skills"])
print("Same data?", loaded == user)

# json.dumps() and json.loads() work with strings.
text = json.dumps({"a": 1})
print(text, "->", json.loads(text))

# ---------- Handling a missing file ----------

try:
    with open(OUTPUT / "missing.json", encoding="utf-8") as file:
        settings = json.load(file)
except FileNotFoundError:
    settings = {}
print("Settings:", settings)
