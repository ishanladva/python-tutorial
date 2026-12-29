# Exercises for topic 07: Collections.
# Replace each "pass" with your answer, then run:
#     pytest 01_beginner/07_collections


# ---------- Easy ----------


def second_item(items):
    """Return the second item of a list.

    Input: a list.
    Output: the item at index 1, or None if the list has fewer than 2 items.
    Sample: second_item(["a", "b", "c"]) -> "b"
    """
    # Write your code here.
    pass


def unique_count(items):
    """Count how many different values a list contains.

    Input: a list.
    Output: the number of unique values.
    Sample: unique_count([1, 2, 2, 3, 3, 3]) -> 3
    """
    # Write your code here.
    pass


def get_or_default(data, key, default):
    """Look up a key in a dictionary.

    Input: a dictionary, a key and a default value.
    Output: the value for the key, or the default if the key is missing.
    Sample: get_or_default({"a": 1}, "b", 0) -> 0
    """
    # Write your code here.
    pass


# ---------- Medium ----------


def word_counts(text):
    """Count how many times each word appears in a text.

    Words are separated by spaces. Count words in lowercase, so "The" and
    "the" are the same word.

    Input: a string.
    Output: a dictionary that maps each word to its count.
    Sample: word_counts("The cat the hat") -> {"the": 2, "cat": 1, "hat": 1}
    """
    # Write your code here.
    pass


def common_items(first, second):
    """Return the items that appear in both lists.

    Input: two lists.
    Output: a sorted list of the shared items, without duplicates.
    Sample: common_items([3, 1, 2, 2], [2, 3, 4]) -> [2, 3]
    """
    # Write your code here.
    pass


def invert_dict(data):
    """Swap the keys and values of a dictionary.

    You can assume that all values are unique.

    Input: a dictionary.
    Output: a new dictionary where each value becomes a key.
    Sample: invert_dict({"a": 1, "b": 2}) -> {1: "a", 2: "b"}
    """
    # Write your code here.
    pass


# ---------- Hard ----------


def group_by_length(words):
    """Group words by their length.

    Input: a list of strings.
    Output: a dictionary that maps each length to a list of the words with
    that length. Keep the words in the same order as the input.
    Sample: group_by_length(["hi", "cat", "yo", "dog"])
        -> {2: ["hi", "yo"], 3: ["cat", "dog"]}
    """
    # Write your code here.
    pass


def transpose(matrix):
    """Swap the rows and columns of a matrix.

    A matrix is a list of rows. Every row is a list with the same length.
    The first row of the result is the first column of the input, and so on.

    Input: a list of lists.
    Output: a new list of lists. An empty matrix gives [].
    Sample: transpose([[1, 2, 3], [4, 5, 6]]) -> [[1, 4], [2, 5], [3, 6]]
    """
    # Write your code here.
    pass
