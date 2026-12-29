# Solutions for topic 05: Loops.
# Try the exercises yourself before you read these.


# ---------- Easy ----------


def sum_to(n):
    # Accumulator pattern. range(1, n + 1) includes n.
    total = 0
    for number in range(1, n + 1):
        total += number
    return total


def factorial(n):
    # Start at 1, not 0, because we multiply.
    # For n = 0 the loop does not run, so the result stays 1.
    result = 1
    for number in range(2, n + 1):
        result *= number
    return result


def count_char(text, char):
    count = 0
    for letter in text:
        if letter == char:
            count += 1
    return count


# ---------- Medium ----------


def sum_of_digits(n):
    # Take off the last digit each time until nothing is left.
    total = 0
    while n > 0:
        total += n % 10
        n //= 10
    return total


def is_prime(n):
    if n < 2:
        return False
    # We only need to test divisors up to the square root of n.
    divisor = 2
    while divisor * divisor <= n:
        if n % divisor == 0:
            return False
        divisor += 1
    return True


def reverse_text(text):
    # Put each new letter in front of the letters we already have.
    result = ""
    for letter in text:
        result = letter + result
    return result


# ---------- Hard ----------


def collatz_steps(n):
    steps = 0
    while n != 1:
        if n % 2 == 0:
            n //= 2
        else:
            n = 3 * n + 1
        steps += 1
    return steps


def count_primes_below(n):
    count = 0
    for candidate in range(2, n):
        # The inner loop looks for a divisor.
        for divisor in range(2, candidate):
            if candidate % divisor == 0:
                break  # found a divisor, so not prime
        else:
            # The loop ended without "break": no divisor, so it is prime.
            count += 1
    return count
