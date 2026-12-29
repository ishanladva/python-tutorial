"""Examples for topic 14: Comprehensions.

Run this file with: python examples.py
"""

# ---------- List comprehensions ----------

squares = [n * n for n in range(1, 6)]
print("Squares:", squares)

numbers = [5, -2, 8, 0, -7, 3]
positives = [n for n in numbers if n > 0]
print("Positive:", positives)

words = ["python", "is", "fun"]
print("Upper:", [word.upper() for word in words])
print("Lengths:", [len(word) for word in words])

# if ... else at the front chooses a value for every item.
signs = ["+" if n > 0 else "-" if n < 0 else "0" for n in numbers]
print("Signs:", signs)

# ---------- Nested ----------

matrix = [[1, 2, 3], [4, 5, 6]]
flat = [n for row in matrix for n in row]
print("Flat:", flat)

doubled = [[n * 2 for n in row] for row in matrix]
print("Doubled matrix:", doubled)

pairs = [(letter, number) for letter in "ab" for number in range(2)]
print("Pairs:", pairs)

# ---------- Set comprehensions ----------

sentence = "the quick brown fox jumps over the lazy dog"
first_letters = {word[0] for word in sentence.split()}
print("First letters:", sorted(first_letters))

# ---------- Dictionary comprehensions ----------

word_lengths = {word: len(word) for word in sentence.split()}
print("Word lengths:", word_lengths)

prices = {"pen": 1.5, "book": 12.0, "mug": 6.0}
cheap = {item: price for item, price in prices.items() if price < 10}
print("Cheap:", cheap)
with_tax = {item: round(price * 1.2, 2) for item, price in prices.items()}
print("With tax:", with_tax)

# ---------- Generator expressions ----------

print("Sum of squares to 100:", sum(n * n for n in range(101)))
print("Any negative?", any(n < 0 for n in numbers))
print("All short words?", all(len(word) <= 6 for word in words))
print("Longest word:", max((len(word), word) for word in sentence.split()))

# ---------- Loop vs comprehension ----------

# When the logic needs several steps, a loop is clearer.
report = []
for item, price in prices.items():
    if price > 5:
        label = "expensive"
    else:
        label = "cheap"
    report.append(f"{item}: {label}")
print(report)
