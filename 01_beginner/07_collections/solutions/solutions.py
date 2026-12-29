# Solutions for topic 07: Collections.
# Try the exercises yourself before you read these.


# ---------- Easy ----------


def second_item(items):
    if len(items) < 2:
        return None
    return items[1]


def unique_count(items):
    # A set keeps only one copy of each value.
    return len(set(items))


def get_or_default(data, key, default):
    # get() returns the default when the key is missing.
    return data.get(key, default)


# ---------- Medium ----------


def word_counts(text):
    counts = {}
    for word in text.lower().split():
        # get(word, 0) starts new words at 0.
        counts[word] = counts.get(word, 0) + 1
    return counts


def common_items(first, second):
    # & keeps values that are in both sets. sorted() returns a list.
    return sorted(set(first) & set(second))


def invert_dict(data):
    inverted = {}
    for key, value in data.items():
        inverted[value] = key
    return inverted


# ---------- Hard ----------


def group_by_length(words):
    groups = {}
    for word in words:
        length = len(word)
        # Create an empty list the first time we see this length.
        if length not in groups:
            groups[length] = []
        groups[length].append(word)
    return groups


def transpose(matrix):
    if not matrix:
        return []
    result = []
    # Column number c of the input becomes row number c of the result.
    for c in range(len(matrix[0])):
        new_row = []
        for row in matrix:
            new_row.append(row[c])
        result.append(new_row)
    return result
