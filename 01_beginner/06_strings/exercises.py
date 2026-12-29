# Exercises for topic 06: Strings.
# Replace each "pass" with your answer, then run:
#     pytest 01_beginner/06_strings


# ---------- Easy ----------


def shout(text):
    """Return the text in uppercase with an exclamation mark at the end.

    Input: a string.
    Output: the uppercase string followed by "!".
    Sample: shout("hello") -> "HELLO!"
    """
    # Write your code here.
    pass


def initials(first_name, last_name):
    """Return the initials of a name, in uppercase, each followed by a dot.

    Input: a first name and a last name (both non-empty).
    Output: a string like "J.D.".
    Sample: initials("jane", "doe") -> "J.D."
    """
    # Write your code here.
    pass


def last_char(text):
    """Return the last character of a string.

    Input: a string, which may be empty.
    Output: the last character, or "" if the string is empty.
    Sample: last_char("Python") -> "n"
    """
    # Write your code here.
    pass


# ---------- Medium ----------


def count_words(text):
    """Count the words in a sentence. Words are separated by spaces.

    Input: a string. It may have extra spaces or be empty.
    Output: the number of words.
    Sample: count_words("  the quick  brown fox ") -> 4
    """
    # Write your code here.
    pass


def mask_card(number):
    """Hide all but the last 4 characters of a card number with "*".

    Input: a string of digits.
    Output: a string of the same length. Only the last 4 characters stay
    visible. Strings with 4 characters or fewer are returned unchanged.
    Sample: mask_card("1234567812345678") -> "************5678"
    """
    # Write your code here.
    pass


def format_price(amount):
    """Format a number as a price in dollars.

    Use a dollar sign, a comma between thousands and 2 decimal places.

    Input: a number, 0 or more.
    Output: a string.
    Sample: format_price(1234.5) -> "$1,234.50"
    """
    # Write your code here.
    pass


# ---------- Hard ----------


def is_palindrome(text):
    """Return True if a text reads the same forwards and backwards.

    Ignore upper and lower case, and ignore every character that is not a
    letter or a digit.

    Input: a string.
    Output: True or False. An empty string counts as a palindrome.
    Sample: is_palindrome("A man, a plan, a canal: Panama") -> True
    """
    # Write your code here.
    pass


def caesar_shift(text, shift):
    """Encode a text with a Caesar cipher.

    Move every letter forward in the alphabet by "shift" places. Wrap
    around after "z", so "z" shifted by 1 is "a". Keep uppercase letters
    uppercase and lowercase letters lowercase. Leave all other characters
    unchanged. A negative shift moves letters backwards.

    Hint: use ord(), chr() and the % operator.

    Input: a string and a whole number.
    Output: the encoded string.
    Sample: caesar_shift("Hello, World!", 3) -> "Khoor, Zruog!"
    """
    # Write your code here.
    pass
