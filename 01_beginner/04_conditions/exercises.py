# Exercises for topic 04: Conditions.
# Replace each "pass" with your answer, then run:
#     pytest 01_beginner/04_conditions
#
# You can use "return" inside an if block. The function stops at the
# first "return" that runs.


# ---------- Easy ----------


def sign(n):
    """Describe whether a number is positive, negative or zero.

    Input: a number n.
    Output: "positive", "negative" or "zero".
    Sample: sign(-3) -> "negative"
    """
    # Write your code here.
    pass


def larger(a, b):
    """Return the larger of two numbers. Do not use max().

    Input: two numbers a and b.
    Output: the larger number. If they are equal, return either one.
    Sample: larger(3, 8) -> 8
    """
    # Write your code here.
    pass


def ticket_price(age):
    """Return the ticket price for a person of a given age.

    Children under 12 pay 5. People aged 65 or more pay 7. Everyone else
    pays 10.

    Input: an age as a whole number, 0 or more.
    Output: the price as a whole number.
    Sample: ticket_price(30) -> 10
    """
    # Write your code here.
    pass


# ---------- Medium ----------


def letter_grade(score):
    """Turn a score from 0 to 100 into a letter grade.

    90-100: "A", 80-89: "B", 70-79: "C", 60-69: "D", below 60: "F".
    Scores below 0 or above 100 give "invalid".

    Input: a score as a number.
    Output: the grade as a string.
    Sample: letter_grade(85) -> "B"
    """
    # Write your code here.
    pass


def day_type(day):
    """Say whether a day is a weekday or a weekend day. Use match.

    Input: a day name with a capital first letter, such as "Monday".
    Output: "weekday" for Monday to Friday, "weekend" for Saturday and
    Sunday, and "unknown" for anything else.
    Sample: day_type("Sunday") -> "weekend"
    """
    # Write your code here.
    pass


def fizzbuzz(n):
    """Return the FizzBuzz word for a number.

    Return "FizzBuzz" if n can be divided by both 3 and 5, "Fizz" if only
    by 3, "Buzz" if only by 5. Otherwise return the number as a string.

    Input: a whole number n, 1 or more.
    Output: a string.
    Sample: fizzbuzz(9) -> "Fizz", fizzbuzz(7) -> "7"
    """
    # Write your code here.
    pass


# ---------- Hard ----------


def triangle_type(a, b, c):
    """Return the type of a triangle from the lengths of its three sides.

    The triangle is "invalid" if any side is 0 or less, or if any two sides
    added together are not longer than the third side.
    Otherwise it is "equilateral" (3 equal sides), "isosceles" (exactly 2
    equal sides) or "scalene" (no equal sides).

    Input: three numbers a, b and c.
    Output: one of the four words above.
    Sample: triangle_type(3, 4, 5) -> "scalene"
    """
    # Write your code here.
    pass


def calculate(a, operator, b):
    """Run a simple calculation. Use match.

    The operator is one of "+", "-", "*" or "/".
    Return None if the operator is unknown, or if you divide by zero.

    Input: a number, an operator string and a number.
    Output: the result, or None.
    Sample: calculate(6, "*", 7) -> 42, calculate(1, "/", 0) -> None
    """
    # Write your code here.
    pass
