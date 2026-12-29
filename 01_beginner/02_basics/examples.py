# Examples for topic 02: Basics.
# Run this file with: python examples.py

# ---------- Variables ----------

# Assignment: the name on the left points to the value on the right.
city = "Lisbon"
population = 545000
print(city, population)

# A variable can get a new value.
temperature = 18
temperature = 21
print("Temperature now:", temperature)

# Constants use UPPER_CASE. Python does not stop you from changing them,
# but the name tells other people not to.
MAX_USERS = 100
print("Max users:", MAX_USERS)

# ---------- Data types ----------

whole = 42
decimal = 3.14
text = "hello"
flag = True
nothing = None

print(type(whole))  # <class 'int'>
print(type(decimal))  # <class 'float'>
print(type(text))  # <class 'str'>
print(type(flag))  # <class 'bool'>
print(type(nothing))  # <class 'NoneType'>

# Only the name of the type:
print(type(whole).__name__)  # int

# ---------- Type conversion ----------

print(int("42"))  # 42
print(float("3.5"))  # 3.5
print(str(7))  # 7 (now a string)
print(int(3.9))  # 3, int() cuts off the decimal part
print(int(-3.9))  # -3
print(int(float("2.5")))  # 2, convert to float first
print(int(" 12 "))  # 12, spaces are ignored
print(round(3.14159, 2))  # 3.14

# ---------- Truthy and falsy ----------

print(bool(0))  # False
print(bool(""))  # False
print(bool(None))  # False
print(bool(5))  # True
print(bool("0"))  # True, because "0" is a non-empty string

# ---------- Output ----------

name = "Ana"
age = 30
print("Name:", name, "Age:", age)
print("a", "b", "c", sep="-")  # a-b-c
print("Loading", end="...")
print("done")  # Loading...done

# ---------- Input ----------

# input() waits for the user to type. Remove the "#" from the next two lines
# to try it. It is commented out so this file can run without a keyboard.
# your_name = input("What is your name? ")
# print("Hello,", your_name)
