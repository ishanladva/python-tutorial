# Examples for topic 04: Conditions.
# Run this file with: python examples.py

# ---------- if / else ----------

age = 20
if age >= 18:
    print("You can vote.")
else:
    print("You are too young to vote.")

# ---------- elif ----------

score = 75
if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
elif score >= 70:
    grade = "C"
else:
    grade = "Fail"
print("Score", score, "gives grade", grade)

# ---------- Combining conditions ----------

temperature = 25
is_sunny = True
if temperature > 20 and is_sunny:
    print("Good day for the beach.")

# Give a complex condition a clear name.
day = "Sunday"
is_weekend = day == "Saturday" or day == "Sunday"
if is_weekend:
    print(day, "is a weekend day.")

# ---------- Nested conditions ----------

has_ticket = True
age = 10
if has_ticket:
    if age < 12:
        print("Child seat")
    else:
        print("Adult seat")
else:
    print("Please buy a ticket.")

# ---------- Truthy values ----------

name = ""
if name:
    print("Hello,", name)
else:
    print("Name is empty.")

# ---------- Conditional expression ----------

age = 16
status = "adult" if age >= 18 else "minor"
print("Status:", status)

# ---------- match ----------

command = "stop"
match command:
    case "start":
        print("Starting")
    case "stop":
        print("Stopping")
    case _:
        print("Unknown command")

# | means "or" inside a pattern.
day = "Saturday"
match day:
    case "Saturday" | "Sunday":
        print(day, "is the weekend")
    case _:
        print(day, "is a weekday")

# A guard adds an extra check.
number = -5
match number:
    case 0:
        print("zero")
    case n if n < 0:
        print(n, "is negative")
    case _:
        print("positive")
