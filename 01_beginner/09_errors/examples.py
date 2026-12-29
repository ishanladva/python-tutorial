"""Examples for topic 09: Errors.

Run this file with: python examples.py
"""

# ---------- try / except ----------

try:
    number = int("abc")
except ValueError:
    print("'abc' is not a number.")

# ---------- Several exceptions ----------


def divide_text(text):
    """Divide 10 by the number in text, and explain any problem."""
    try:
        result = 10 / int(text)
    except ValueError:
        return "Please type a whole number."
    except ZeroDivisionError:
        return "Zero is not allowed."
    return f"10 / {text} = {result}"


print(divide_text("4"))
print(divide_text("abc"))
print(divide_text("0"))

# ---------- Getting the message with "as" ----------

try:
    {"a": 1}["b"]
except KeyError as error:
    print("Missing key:", error)

# ---------- else and finally ----------

for text in ["42", "oops"]:
    try:
        number = int(text)
    except ValueError:
        print(text, "-> not a number")
    else:
        print(text, "-> converted to", number)
    finally:
        print("   finished checking", text)

# ---------- Raising exceptions ----------


def set_age(age):
    """Return age if it is valid, otherwise raise ValueError."""
    if age < 0:
        raise ValueError(f"Age cannot be negative: {age}")
    return age


try:
    set_age(-5)
except ValueError as error:
    print("Error:", error)

# ---------- Re-raising ----------


def load_number(text):
    """Convert text to int. Print a note, then let the error continue."""
    try:
        return int(text)
    except ValueError:
        print("load_number: could not convert", text)
        raise


try:
    load_number("x")
except ValueError:
    print("The caller handled the re-raised error.")

# ---------- Custom exceptions ----------


class InsufficientFundsError(Exception):
    """Raised when an account does not have enough money."""


def withdraw(balance, amount):
    """Return the new balance after taking out amount."""
    if amount > balance:
        raise InsufficientFundsError(f"Cannot take {amount} from {balance}.")
    return balance - amount


try:
    withdraw(50, 80)
except InsufficientFundsError as error:
    print("Bank says:", error)

# ---------- LBYL vs EAFP ----------

stock = {"apples": 3}

# LBYL: look before you leap.
if "pears" in stock:
    print(stock["pears"])
else:
    print("LBYL: no pears")

# EAFP: easier to ask forgiveness than permission.
try:
    print(stock["pears"])
except KeyError:
    print("EAFP: no pears")
