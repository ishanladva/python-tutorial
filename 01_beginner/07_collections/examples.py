# Examples for topic 07: Collections.
# Run this file with: python examples.py

# ---------- Lists ----------

fruits = ["apple", "banana", "cherry"]
print(fruits[0], fruits[-1], fruits[0:2])

fruits[1] = "blueberry"
fruits.append("date")
fruits.insert(0, "avocado")
fruits.remove("cherry")
last = fruits.pop()
print("Removed:", last)
print("Fruits:", fruits)

numbers = [5, 3, 8, 1]
print("sorted:", sorted(numbers))
print("original:", numbers)
numbers.sort(reverse=True)
print("after sort:", numbers)
print("sum, min, max:", sum(numbers), min(numbers), max(numbers))
print("8 in numbers?", 8 in numbers)

for index, fruit in enumerate(fruits):
    print(index, fruit)

names = ["Ana", "Ben", "Cleo"]
ages = [30, 25, 41]
for name, age in zip(names, ages, strict=True):
    print(f"{name} is {age}")

# Build a new list with a loop.
squares = []
for n in range(1, 6):
    squares.append(n * n)
print("Squares:", squares)

# ---------- Tuples ----------

point = (3, 4)
x, y = point  # unpacking
print("x =", x, "y =", y)

single = (5,)  # the comma makes it a tuple
print(type(single).__name__)  # tuple

# Swap two variables with tuple unpacking.
a, b = 1, 2
a, b = b, a
print("a =", a, "b =", b)

# ---------- Sets ----------

# set() turns a list into a set. The duplicate "red" disappears.
colours = set(["red", "green", "red"])
colours.add("blue")
colours.discard("red")
print("Colours:", sorted(colours))  # sorted() gives a fixed order to print

set_a = {1, 2, 3}
set_b = {2, 3, 4}
print("both:", set_a & set_b)
print("either:", set_a | set_b)
print("only in a:", set_a - set_b)

with_duplicates = [3, 1, 3, 2, 1]
print("Unique:", sorted(set(with_duplicates)))

# ---------- Dictionaries ----------

person = {"name": "Ana", "age": 30}
person["age"] = 31
person["city"] = "Rome"
print(person)
print(person.get("email", "no email"))
del person["city"]

for key, value in person.items():
    print(f"{key}: {value}")

# Counting words with a dictionary.
counts = {}
for word in "the cat and the hat".split():
    counts[word] = counts.get(word, 0) + 1
print("Counts:", counts)

# ---------- Nested collections ----------

matrix = [[1, 2, 3], [4, 5, 6]]
print("Row 1, column 0:", matrix[1][0])  # 4

users = [{"name": "Ana", "admin": True}, {"name": "Ben", "admin": False}]
for user in users:
    if user["admin"]:
        print(user["name"], "is an admin")

# ---------- Copying ----------

original = [1, 2]
alias = original  # same list
copy = original.copy()  # new list
alias.append(3)
print("original:", original)  # [1, 2, 3]
print("copy:", copy)  # [1, 2]
