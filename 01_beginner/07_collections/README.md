# 07 Collections

## What it is

A **collection** holds many values in one variable. Python has four built-in
collections:

| Type | Example | Ordered | Can change | Duplicates |
|---|---|---|---|---|
| `list` | `[1, 2, 2]` | yes | yes | yes |
| `tuple` | `(1, 2, 2)` | yes | no | yes |
| `set` | `{1, 2}` | no | yes | no |
| `dict` | `{"a": 1}` | yes (insertion order) | yes | keys: no |

A value that can change is called **mutable**. A value that cannot change is
called **immutable**.

## Why it matters

Real programs work with groups of data: a shopping cart, the users of an app
or the words in a document. Collections let you store, search and change
this data.

## Lists

A **list** is an ordered group of values inside square brackets. Each value
is called an **item** or **element**.

```python
fruits = ["apple", "banana", "cherry"]
print(fruits[0])    # apple
print(fruits[-1])   # cherry
print(fruits[0:2])  # ['apple', 'banana']
print(len(fruits))  # 3
```

Indexing and slicing work just like strings (topic 06). But lists are
mutable, so you can change them:

```python
fruits[1] = "blueberry"     # replace an item
fruits.append("date")       # add to the end
fruits.insert(0, "avocado") # add at an index
fruits.remove("cherry")     # remove the first matching value
last = fruits.pop()         # remove and return the last item
print(fruits)  # ['avocado', 'apple', 'blueberry']
```

Useful tools:

| Tool | What it does |
|---|---|
| `x in items` | `True` if `x` is in the list |
| `items.index(x)` | position of the first `x` |
| `items.count(x)` | how many times `x` appears |
| `items.sort()` | sorts the list in place |
| `sorted(items)` | returns a **new** sorted list |
| `items.reverse()` | reverses the list in place |
| `sum(items)`, `min(items)`, `max(items)` | total, smallest, largest |

```python
numbers = [3, 1, 2]
print(sorted(numbers))                # [1, 2, 3]
print(sorted(numbers, reverse=True))  # [3, 2, 1]
print(numbers)                        # [3, 1, 2], unchanged
numbers.sort()
print(numbers)                        # [1, 2, 3], changed
```

### Looping over a list

```python
for fruit in ["apple", "banana"]:
    print(fruit)
```

`enumerate()` gives the index and the item together:

```python
for index, fruit in enumerate(["apple", "banana"]):
    print(index, fruit)  # 0 apple, then 1 banana
```

`zip()` walks through two lists side by side:

```python
names = ["Ana", "Ben"]
ages = [30, 25]
for name, age in zip(names, ages, strict=True):
    print(name, age)
```

`strict=True` raises an error if the lists have different lengths. Without
it, `zip()` silently stops at the end of the shorter list.

## Tuples

A **tuple** is like a list, but immutable. Use round brackets.

```python
point = (3, 4)
print(point[0])  # 3
# point[0] = 5   # TypeError: tuples cannot change
```

A tuple with one item needs a comma: `(5,)`.

**Unpacking** puts each item of a tuple into its own variable:

```python
x, y = point
print(x, y)  # 3 4
```

Use a tuple for a fixed group of values that belong together, such as a
point `(x, y)` or a date `(2026, 12, 29)`.

## Sets

A **set** holds unique values with no order. Use curly brackets, or `set()`
for an empty set (`{}` makes an empty dictionary).

```python
colours = {"red", "green", "red"}
print(colours)         # {'red', 'green'} (order may vary)
colours.add("blue")
colours.discard("red")
print("green" in colours)  # True
```

Sets are very fast for `in` checks. They also support maths operations:

```python
a = {1, 2, 3}
b = {2, 3, 4}
print(a & b)  # {2, 3}       in both (intersection)
print(a | b)  # {1, 2, 3, 4} in either (union)
print(a - b)  # {1}          in a but not b (difference)
```

A quick way to remove duplicates from a list: `list(set(items))`. The order
is lost, so use `sorted(set(items))` if you need a fixed order.

## Dictionaries

A **dictionary** (`dict`) stores **key-value pairs**. You look up a value by
its key, like a word in a real dictionary.

```python
person = {"name": "Ana", "age": 30}
print(person["name"])  # Ana
person["age"] = 31     # change a value
person["city"] = "Rome"  # add a new pair
del person["city"]     # remove a pair
```

Keys must be unique and immutable (strings, numbers and tuples are fine).

`person["email"]` causes a `KeyError` if the key does not exist. Use
`get()` to give a default value instead:

```python
print(person.get("email"))             # None
print(person.get("email", "unknown"))  # unknown
```

### Looping over a dictionary

```python
for key in person:
    print(key)
for value in person.values():
    print(value)
for key, value in person.items():
    print(key, "=", value)
```

### Counting with a dictionary

```python
counts = {}
for word in ["a", "b", "a"]:
    counts[word] = counts.get(word, 0) + 1
print(counts)  # {'a': 2, 'b': 1}
```

## Nested collections

Collections can hold other collections:

```python
matrix = [[1, 2], [3, 4]]
print(matrix[1][0])  # 3

users = [{"name": "Ana"}, {"name": "Ben"}]
print(users[1]["name"])  # Ben
```

## Copying

Assignment does not copy a list. Both names point to the **same** list. This
is called **aliasing**.

```python
a = [1, 2]
b = a
b.append(3)
print(a)  # [1, 2, 3], a changed too!
```

To make a real copy, use `a.copy()` or `list(a)` or `a[:]`.

## Common mistakes

- **Using `{}` for an empty set.** `{}` is an empty dictionary. Use `set()`.
- **Changing a list while looping over it.** Items get skipped. Loop over a
  copy, or build a new list.
- **Thinking `b = a` copies a list.** It does not. Use `a.copy()`.
- **`x = items.sort()`.** `sort()` returns `None`. Use `x = sorted(items)`.
- **Reading a missing key with `d[key]`.** Use `d.get(key)` if the key may
  be missing.

## Best practices

- Use a list for an ordered group of similar items.
- Use a tuple for a fixed group of related values.
- Use a set for unique items and fast `in` checks.
- Use a dict to look up values by a key.
- Use plural names for collections: `users`, `prices`.

## Exercises

Open [exercises.py](exercises.py). Check your work with:

```bash
pytest 01_beginner/07_collections
```

## Interview questions

1. **What is the difference between a list and a tuple?**
   A list is mutable: you can add, remove and change items. A tuple is
   immutable. Tuples are often used for fixed records and can be dict keys.

2. **How do you remove duplicates from a list?**
   Convert it to a set: `set(items)`. Use `sorted(set(items))` to get an
   ordered list back.

3. **What is the difference between `d[key]` and `d.get(key)`?**
   `d[key]` raises a `KeyError` if the key is missing. `d.get(key)` returns
   `None`, or a default you choose.

4. **What is the difference between `sort()` and `sorted()`?**
   `items.sort()` changes the list in place and returns `None`.
   `sorted(items)` returns a new sorted list and works with any collection.

5. **Why does changing `b` also change `a` after `b = a`?**
   Both names point to the same list object. Use `a.copy()` to make an
   independent copy.

## Summary

- `list`: ordered and mutable. `tuple`: ordered and immutable.
- `set`: unique items, fast `in` checks, maths operations.
- `dict`: key-value pairs. Use `get()` for keys that may be missing.
- `enumerate()` gives indexes, `zip()` pairs items from two lists.
- `b = a` does not copy. Use `a.copy()`.
