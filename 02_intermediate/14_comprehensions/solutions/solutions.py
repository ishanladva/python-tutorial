"""Solutions for topic 14: Comprehensions.

Try the exercises yourself before you read these.
"""

# ---------- Easy ----------


def squares(n):
    """Return the squares of the whole numbers from 1 to n."""
    return [i * i for i in range(1, n + 1)]


def evens(numbers):
    """Return only the even numbers, in the same order."""
    # "if" at the end filters.
    return [n for n in numbers if n % 2 == 0]


def word_lengths(words):
    """Map each word to its length."""
    return {word: len(word) for word in words}


# ---------- Medium ----------


def flatten(matrix):
    """Turn a list of lists into one flat list."""
    # Outer loop first, just like nested for loops.
    return [item for row in matrix for item in row]


def invert(mapping):
    """Swap the keys and values of a dictionary."""
    return {value: key for key, value in mapping.items()}


def pass_or_fail(scores, pass_mark):
    """Label each student as "pass" or "fail"."""
    # "if ... else" at the front chooses a value for every item.
    return {
        name: "pass" if score >= pass_mark else "fail" for name, score in scores.items()
    }


# ---------- Hard ----------


def transpose(matrix):
    """Swap the rows and columns of a matrix."""
    if not matrix:
        return []
    # For each column index, collect that column from every row.
    return [[row[c] for row in matrix] for c in range(len(matrix[0]))]


def pythagorean_triples(limit):
    """Find all whole-number right triangles with sides up to limit."""
    # Starting b at a + 1 and c at b + 1 keeps a < b < c, and the loops
    # already produce the triples in sorted order.
    return [
        (a, b, c)
        for a in range(1, limit + 1)
        for b in range(a + 1, limit + 1)
        for c in range(b + 1, limit + 1)
        if a * a + b * b == c * c
    ]
