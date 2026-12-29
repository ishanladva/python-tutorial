# Examples for topic 06: Strings.
# Run this file with: python examples.py

word = "Python"

# ---------- Length and indexing ----------

print(len(word))  # 6
print(word[0])  # P
print(word[-1])  # n

# ---------- Slicing ----------

print(word[0:2])  # Py
print(word[2:])  # thon
print(word[:3])  # Pyt
print(word[-3:])  # hon
print(word[::2])  # Pto
print(word[::-1])  # nohtyP

# Slices never go out of range.
print(word[2:100])  # thon

# ---------- Immutability ----------

animal = "cat"
animal = "b" + animal[1:]  # build a new string
print(animal)  # bat

# ---------- Methods ----------

messy = "   Hello, World!   "
print(messy.strip())  # Hello, World!
print(messy.strip().upper())  # HELLO, WORLD!
print(messy.strip().lower())  # hello, world!
print("ana lee".title())  # Ana Lee
print("I like cats".replace("cats", "dogs"))  # I like dogs
print("hello".find("l"))  # 2
print("hello".find("z"))  # -1
print("hello".count("l"))  # 2
print("report.pdf".endswith(".pdf"))  # True
print("2026".isdigit())  # True
print("abc1".isalpha())  # False

# split() and join()
words = "the quick  brown fox".split()
print(words)  # ['the', 'quick', 'brown', 'fox']
print(len(words))  # 4
print("2026-12-29".split("-"))  # ['2026', '12', '29']
print(" ".join(words))  # the quick brown fox

# ---------- f-strings ----------

name = "Ana"
age = 30
price = 1234.5
print(f"{name} is {age} years old.")
print(f"Next year {name} will be {age + 1}.")
print(f"Price: ${price:,.2f}")  # Price: $1,234.50
print(f"Pi is about {3.14159:.2f}")  # Pi is about 3.14
print(f"Order number: {42:05}")  # Order number: 00042
print(f"{age=}")  # age=30

# A simple table with alignment.
print(f"{'Item':<10}{'Price':>8}")
print(f"{'Coffee':<10}{2.5:>8.2f}")
print(f"{'Cake':<10}{4.75:>8.2f}")

# ---------- Characters and codes ----------

print(ord("A"))  # 65
print(chr(66))  # B
print(chr(ord("a") + 2))  # c

# ---------- A loop over a string ----------

sentence = "Hello World"
upper_count = 0
for char in sentence:
    if char.isupper():
        upper_count += 1
print("Uppercase letters:", upper_count)  # 2
