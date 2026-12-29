"""Examples for topic 23: Internals.

Run this file with: python examples.py
"""

import copy
import dis
import gc
import sys
import weakref
from functools import total_ordering

# ---------- Names and objects ----------

a = [1, 2]
b = a
b.append(3)
print("a after changing b:", a)
other = [1, 2, 3]
print("a is b:", a is b, "| a == other:", a == other, "| a is other:", a is other)
print("id(a) == id(b):", id(a) == id(b))


def change(items: list[int]) -> None:
    items.append(99)  # mutates the caller's list
    items = [0]  # only rebinds the local name


numbers = [1]
change(numbers)
print("After change():", numbers)

# ---------- Copies ----------

nested = [[1, 2], [3]]
shallow = copy.copy(nested)
deep = copy.deepcopy(nested)
nested[0].append(9)
print("shallow:", shallow, "| deep:", deep)

# ---------- Immutability and hashing ----------

text = "hi"
before = id(text)
text += "!"
print("str += makes a new object:", id(text) != before)
print("hash of a tuple:", hash((1, 2)) == hash((1, 2)))
try:
    hash([1, 2])
except TypeError as error:
    print("Lists are not hashable:", error)

# ---------- Reference counting ----------

data: list[int] = []
print("refcount:", sys.getrefcount(data))
alias = data
print("refcount with alias:", sys.getrefcount(data))
del alias
print("refcount after del:", sys.getrefcount(data))

# ---------- Cycles, gc and weak references ----------


class Node:
    def __init__(self, name: str) -> None:
        self.name = name
        self.partner: Node | None = None


first, second = Node("first"), Node("second")
first.partner, second.partner = second, first  # a reference cycle
watcher = weakref.ref(first)
del first, second
print("Alive before gc.collect():", watcher() is not None)
gc.collect()
print("Alive after gc.collect():", watcher() is not None)

cache: weakref.WeakValueDictionary[str, Node] = weakref.WeakValueDictionary()
node = Node("temp")
cache["temp"] = node
print("In cache:", "temp" in cache)
del node
gc.collect()
print("In cache after del:", "temp" in cache)

# ---------- __slots__ and sizes ----------


class WithDict:
    def __init__(self, x: int, y: int) -> None:
        self.x, self.y = x, y


class WithSlots:
    __slots__ = ("x", "y")

    def __init__(self, x: int, y: int) -> None:
        self.x, self.y = x, y


normal, slotted = WithDict(1, 2), WithSlots(1, 2)
print("Size with __dict__:", sys.getsizeof(normal) + sys.getsizeof(normal.__dict__))
print("Size with __slots__:", sys.getsizeof(slotted))
try:
    slotted.z = 3  # type: ignore[attr-defined]
except AttributeError as error:
    print("No new attributes:", error)

# ---------- The data model ----------


@total_ordering
class Money:
    """Money in cents, with operators."""

    def __init__(self, cents: int) -> None:
        self.cents = cents

    def __repr__(self) -> str:
        return f"Money({self.cents})"

    def __add__(self, other: object) -> "Money":
        if not isinstance(other, Money):
            return NotImplemented
        return Money(self.cents + other.cents)

    def __mul__(self, factor: object) -> "Money":
        if not isinstance(factor, int):
            return NotImplemented
        return Money(self.cents * factor)

    __rmul__ = __mul__  # 3 * money works too

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Money):
            return NotImplemented
        return self.cents == other.cents

    def __lt__(self, other: object) -> bool:
        if not isinstance(other, Money):
            return NotImplemented
        return self.cents < other.cents

    def __hash__(self) -> int:
        return hash(self.cents)

    def __bool__(self) -> bool:
        return self.cents != 0


print(Money(150) + Money(50), 3 * Money(10), Money(5) * 2)
print("<=, > from total_ordering:", Money(1) <= Money(2), Money(3) > Money(2))
print("As dict keys:", {Money(1): "one"}[Money(1)])
print("bool(Money(0)):", bool(Money(0)))
try:
    Money(1) + 5  # type: ignore[operator]
except TypeError as error:
    print("NotImplemented becomes:", error)


class Deck:
    """A sequence: len(), indexing, slicing, in and for all work."""

    def __init__(self) -> None:
        self.cards = [f"{rank}{suit}" for suit in "SHDC" for rank in "A23456789TJQK"]

    def __len__(self) -> int:
        return len(self.cards)

    def __getitem__(self, index: int | slice) -> str | list[str]:
        return self.cards[index]


deck = Deck()
print("len:", len(deck), "| first:", deck[0], "| slice:", deck[:3])
# "in" and "for" fall back to __getitem__ when there is no __contains__ or
# __iter__. Type checkers do not know this old protocol, hence the ignores.
print("'QH' in deck:", "QH" in deck)  # type: ignore[operator]
print("Iterating:", [card for card in deck][-2:])  # type: ignore[attr-defined]

# ---------- Bytecode ----------

print("Bytecode of a + b:")
dis.dis(lambda x, y: x + y)
