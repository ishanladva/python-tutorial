# Exercises for topic 05: Loops.
# Replace each "pass" with your answer, then run:
#     pytest 01_beginner/05_loops


# ---------- Easy ----------


def sum_to(n):
    """Return the sum of all whole numbers from 1 to n. Use a loop.

    Input: a whole number n, 0 or more.
    Output: 1 + 2 + ... + n. For n = 0, return 0.
    Sample: sum_to(4) -> 10
    """
    # Write your code here.
    pass


def factorial(n):
    """Return n factorial: 1 * 2 * 3 * ... * n.

    Input: a whole number n, 0 or more.
    Output: the factorial. By definition, factorial(0) is 1.
    Sample: factorial(5) -> 120
    """
    # Write your code here.
    pass


def count_char(text, char):
    """Count how many times a character appears in a string. Use a loop.

    Input: a string and a single character.
    Output: the number of times char appears in text (case matters).
    Sample: count_char("banana", "a") -> 3
    """
    # Write your code here.
    pass


# ---------- Medium ----------


def sum_of_digits(n):
    """Return the sum of the digits of a whole number. Use a while loop.

    Hint: n % 10 gives the last digit, n // 10 removes it.

    Input: a whole number n, 0 or more.
    Output: the sum of its digits.
    Sample: sum_of_digits(1234) -> 10
    """
    # Write your code here.
    pass


def is_prime(n):
    """Return True if n is a prime number.

    A prime number is a whole number above 1 that can only be divided by 1
    and itself.

    Input: a whole number n.
    Output: True or False.
    Sample: is_prime(7) -> True, is_prime(8) -> False
    """
    # Write your code here.
    pass


def reverse_text(text):
    """Return a string backwards. Use a loop, not slicing.

    Input: a string.
    Output: the same characters in reverse order.
    Sample: reverse_text("hello") -> "olleh"
    """
    # Write your code here.
    pass


# ---------- Hard ----------


def collatz_steps(n):
    """Count the steps needed to reach 1 in the Collatz sequence.

    Start with n. If n is even, divide it by 2. If n is odd, change it to
    3 * n + 1. Repeat until n is 1. Count how many steps that takes.

    Input: a whole number n, 1 or more.
    Output: the number of steps. collatz_steps(1) is 0.
    Sample: collatz_steps(6) -> 8 (6, 3, 10, 5, 16, 8, 4, 2, 1)
    """
    # Write your code here.
    pass


def count_primes_below(n):
    """Count the prime numbers that are smaller than n.

    Use nested loops. Do not call is_prime().

    Input: a whole number n, 0 or more.
    Output: how many primes are below n.
    Sample: count_primes_below(10) -> 4 (2, 3, 5 and 7)
    """
    # Write your code here.
    pass
