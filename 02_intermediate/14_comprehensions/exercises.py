"""Exercises for topic 14: Comprehensions.

Replace each "pass" with your answer, then run:
    pytest 02_intermediate/14_comprehensions

Solve each exercise with one comprehension (list, set or dict).
"""

# ---------- Easy ----------


def squares(n):
    """Return the squares of the whole numbers from 1 to n.

    Input: a whole number n, 0 or more.
    Output: a list [1, 4, 9, ..., n * n].
    Sample: squares(4) -> [1, 4, 9, 16]
    """
    # Write your code here.
    pass


def evens(numbers):
    """Return only the even numbers, in the same order.

    Input: a list of whole numbers.
    Output: a new list with the even numbers.
    Sample: evens([1, 2, 3, 4]) -> [2, 4]
    """
    # Write your code here.
    pass


def word_lengths(words):
    """Map each word to its length.

    Input: a list of strings.
    Output: a dict {word: length}.
    Sample: word_lengths(["hi", "cat"]) -> {"hi": 2, "cat": 3}
    """
    # Write your code here.
    pass


# ---------- Medium ----------


def flatten(matrix):
    """Turn a list of lists into one flat list.

    Input: a list of lists.
    Output: all items in order, in one list.
    Sample: flatten([[1, 2], [3], []]) -> [1, 2, 3]
    """
    # Write your code here.
    pass


def invert(mapping):
    """Swap the keys and values of a dictionary.

    Input: a dict whose values are all different.
    Output: a new dict {value: key}.
    Sample: invert({"a": 1, "b": 2}) -> {1: "a", 2: "b"}
    """
    # Write your code here.
    pass


def pass_or_fail(scores, pass_mark):
    """Label each student as "pass" or "fail".

    Input: a dict {name: score} and the lowest passing score.
    Output: a dict {name: "pass" or "fail"}.
    Sample: pass_or_fail({"Ana": 70, "Ben": 40}, 50)
        -> {"Ana": "pass", "Ben": "fail"}
    """
    # Write your code here.
    pass


# ---------- Hard ----------


def transpose(matrix):
    """Swap the rows and columns of a matrix. Use a nested comprehension.

    Input: a list of rows, all with the same length.
    Output: a new list of lists. An empty matrix gives [].
    Sample: transpose([[1, 2, 3], [4, 5, 6]]) -> [[1, 4], [2, 5], [3, 6]]
    """
    # Write your code here.
    pass


def pythagorean_triples(limit):
    """Find all whole-number right triangles with sides up to limit.

    A triple (a, b, c) has a < b < c <= limit and a * a + b * b == c * c.

    Input: a whole number limit.
    Output: a list of tuples, sorted by a, then b.
    Sample: pythagorean_triples(13) -> [(3, 4, 5), (5, 12, 13), (6, 8, 10)]
    """
    # Write your code here.
    pass
