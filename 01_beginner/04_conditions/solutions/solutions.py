# Solutions for topic 04: Conditions.
# Try the exercises yourself before you read these.


# ---------- Easy ----------


def sign(n):
    if n > 0:
        return "positive"
    elif n < 0:
        return "negative"
    else:
        return "zero"


def larger(a, b):
    # A conditional expression is enough for a choice between two values.
    return a if a >= b else b


def ticket_price(age):
    if age < 12:
        return 5
    elif age >= 65:
        return 7
    else:
        return 10


# ---------- Medium ----------


def letter_grade(score):
    # Check for invalid scores first, then go from the highest grade down.
    if score < 0 or score > 100:
        return "invalid"
    elif score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    else:
        return "F"


def day_type(day):
    # "|" lets one case match several values.
    match day:
        case "Monday" | "Tuesday" | "Wednesday" | "Thursday" | "Friday":
            return "weekday"
        case "Saturday" | "Sunday":
            return "weekend"
        case _:
            return "unknown"


def fizzbuzz(n):
    # Check "both" first. Otherwise 15 would stop at the "Fizz" branch.
    if n % 3 == 0 and n % 5 == 0:
        return "FizzBuzz"
    elif n % 3 == 0:
        return "Fizz"
    elif n % 5 == 0:
        return "Buzz"
    else:
        return str(n)


# ---------- Hard ----------


def triangle_type(a, b, c):
    # Rule out impossible triangles first.
    if a <= 0 or b <= 0 or c <= 0:
        return "invalid"
    if a + b <= c or a + c <= b or b + c <= a:
        return "invalid"
    # Now count equal sides.
    if a == b == c:
        return "equilateral"
    elif a == b or b == c or a == c:
        return "isosceles"
    else:
        return "scalene"


def calculate(a, operator, b):
    match operator:
        case "+":
            return a + b
        case "-":
            return a - b
        case "*":
            return a * b
        # The guard stops a division by zero.
        case "/" if b != 0:
            return a / b
        case _:
            # Unknown operator, or "/" with b == 0.
            return None
