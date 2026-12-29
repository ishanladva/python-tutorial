# Solutions for topic 06: Strings.
# Try the exercises yourself before you read these.


# ---------- Easy ----------


def shout(text):
    return text.upper() + "!"


def initials(first_name, last_name):
    # Index 0 is the first letter. An f-string puts the parts together.
    return f"{first_name[0].upper()}.{last_name[0].upper()}."


def last_char(text):
    # A slice never fails, even on an empty string. text[-1] would fail.
    return text[-1:]


# ---------- Medium ----------


def count_words(text):
    # split() with no argument ignores extra spaces.
    return len(text.split())


def mask_card(number):
    if len(number) <= 4:
        return number
    hidden = "*" * (len(number) - 4)
    return hidden + number[-4:]


def format_price(amount):
    # "," adds the thousands separator, ".2f" gives 2 decimal places.
    return f"${amount:,.2f}"


# ---------- Hard ----------


def is_palindrome(text):
    # Keep only letters and digits, in lowercase.
    cleaned = ""
    for char in text:
        if char.isalnum():
            cleaned += char.lower()
    # A palindrome equals its reverse.
    return cleaned == cleaned[::-1]


def caesar_shift(text, shift):
    result = ""
    for char in text:
        if "a" <= char <= "z":
            start = ord("a")
        elif "A" <= char <= "Z":
            start = ord("A")
        else:
            result += char
            continue
        # Turn the letter into 0-25, shift it, wrap with % 26, turn it back.
        position = (ord(char) - start + shift) % 26
        result += chr(start + position)
    return result
