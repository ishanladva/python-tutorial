# Examples for topic 05: Loops.
# Run this file with: python examples.py

# ---------- for with range() ----------

for i in range(1, 4):
    print("Round", i)

# Count down with a negative step.
for i in range(5, 0, -1):
    print(i, end=" ")
print("Lift off!")

# Use _ when you do not need the loop variable.
for _ in range(2):
    print("Hello")

# ---------- for over a string ----------

for letter in "cat":
    print(letter)

# ---------- Accumulator pattern ----------

total = 0
for number in range(1, 6):
    total += number
print("Sum of 1 to 5:", total)  # 15

vowels = 0
for letter in "programming":
    if letter in "aeiou":
        vowels += 1
print("Vowels in 'programming':", vowels)  # 3

# Build a reversed string.
reversed_word = ""
for letter in "abc":
    reversed_word = letter + reversed_word
print(reversed_word)  # cba

# ---------- while ----------

count = 3
while count > 0:
    print(count)
    count -= 1
print("Go!")

# How many times can we halve 100 before it drops below 1?
value = 100
steps = 0
while value >= 1:
    value /= 2
    steps += 1
print("Halving steps:", steps)  # 7

# ---------- break and continue ----------

for n in range(1, 10):
    if n == 5:
        break  # stop the loop
    print("break demo:", n)

for n in range(1, 6):
    if n % 2 == 0:
        continue  # skip even numbers
    print("continue demo:", n)

# while True with break: stop when we find the first square above 50.
n = 1
while True:
    if n * n > 50:
        break
    n += 1
print("First number whose square is above 50:", n)  # 8

# ---------- else on a loop ----------

number = 13
for divisor in range(2, number):
    if number % divisor == 0:
        print(number, "is not prime")
        break
else:
    # Runs only because the loop never hit "break".
    print(number, "is prime")

# ---------- Nested loops ----------

for row in range(1, 4):
    line = ""
    for col in range(1, 4):
        line += str(row * col) + " "
    print(line)
