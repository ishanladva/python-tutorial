# Examples for topic 03: Operators.
# Run this file with: python examples.py

# ---------- Arithmetic ----------

a = 7
b = 2
print("a + b =", a + b)  # 9
print("a - b =", a - b)  # 5
print("a * b =", a * b)  # 14
print("a / b =", a / b)  # 3.5
print("a // b =", a // b)  # 3
print("a % b =", a % b)  # 1
print("a ** b =", a**b)  # 49

# Floor division rounds down, also for negative numbers.
print(-7 // 2)  # -4

# The last digit of a number, and the number without its last digit.
number = 1234
print(number % 10)  # 4
print(number // 10)  # 123

# ---------- Precedence ----------

print(2 + 3 * 4)  # 14
print((2 + 3) * 4)  # 20

# ---------- Strings ----------

print("Py" + "thon")  # Python
print("ha" * 3)  # hahaha
age = 30
print("Age: " + str(age))  # convert the number first

# ---------- Assignment operators ----------

score = 10
score += 5  # score = score + 5
score *= 2  # score = score * 2
print("Score:", score)  # 30

# ---------- Comparison ----------

print(5 == 5)  # True
print(5 != 3)  # True
print(3 >= 5)  # False
print(18 <= 25 < 65)  # True, chained comparison
print("apple" < "banana")  # True

# Floats are not always exact.
print(0.1 + 0.2)  # 0.30000000000000004
print(0.1 + 0.2 == 0.3)  # False
print(round(0.1 + 0.2, 2) == 0.3)  # True

# ---------- Logical ----------

age = 20
has_ticket = True
print(age >= 18 and has_ticket)  # True
print(age < 12 or age > 65)  # False
print(not has_ticket)  # False

# ---------- Membership and identity ----------

print("a" in "cat")  # True
print("z" not in "cat")  # True
result = None
print(result is None)  # True
