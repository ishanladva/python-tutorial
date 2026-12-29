import collections.abc
import typing
from typing import get_type_hints

import pytest

from tools.loader import load

ex = load(__file__)


class Square:
    def __init__(self, side: float) -> None:
        self.side = side

    def area(self) -> float:
        return self.side**2


class Blob:
    pass


# ---------- add, greet, find_index ----------


def test_add():
    assert ex.add(2, 3) == 5
    assert ex.add(-1, 1) == 0


def test_add_hints():
    assert get_type_hints(ex.add) == {"a": int, "b": int, "return": int}


@pytest.mark.parametrize(
    ("args", "expected"),
    [
        (("Ana",), "Hello, Ana!"),
        (("Ana", 2), "Hello, Ana! Hello, Ana!"),
        (("Bo", 3), "Hello, Bo! Hello, Bo! Hello, Bo!"),
        (("Bo", 0), ""),
    ],
)
def test_greet(args, expected):
    assert ex.greet(*args) == expected


def test_greet_hints():
    assert get_type_hints(ex.greet) == {"name": str, "times": int, "return": str}


@pytest.mark.parametrize(
    ("items", "target", "expected"),
    [
        (["a", "b"], "b", 1),
        (["a", "b", "a"], "a", 0),
        (["a"], "z", None),
        ([], "a", None),
    ],
)
def test_find_index(items, target, expected):
    assert ex.find_index(items, target) == expected


def test_find_index_hints():
    assert get_type_hints(ex.find_index) == {
        "items": list[str],
        "target": str,
        "return": int | None,
    }


# ---------- word_lengths ----------


def test_word_lengths():
    assert ex.word_lengths(("hi", "cat")) == {"hi": 2, "cat": 3}
    assert ex.word_lengths(w for w in ["a"]) == {"a": 1}
    assert ex.word_lengths([]) == {}


def test_word_lengths_hints():
    assert get_type_hints(ex.word_lengths) == {
        "words": collections.abc.Iterable[str],
        "return": dict[str, int],
    }


# ---------- first ----------


@pytest.mark.parametrize(
    ("items", "expected"), [([3, 1], 3), ("abc", "a"), ((None, 1), None), ([], None)]
)
def test_first(items, expected):
    assert ex.first(items) == expected


def test_first_is_generic():
    assert len(ex.first.__type_params__) == 1
    (t,) = ex.first.__type_params__
    hints = get_type_hints(ex.first)
    assert hints["items"] == collections.abc.Sequence[t]
    assert hints["return"] == t | None


# ---------- Movie ----------


def test_movie_is_typed_dict():
    assert typing.is_typeddict(ex.Movie)
    assert get_type_hints(ex.Movie) == {"title": str, "year": int}


def test_make_movie():
    movie = ex.make_movie("Up", 2009)
    assert movie == {"title": "Up", "year": 2009}
    assert type(movie) is dict


def test_make_movie_hints():
    assert get_type_hints(ex.make_movie) == {
        "title": str,
        "year": int,
        "return": ex.Movie,
    }


# ---------- Stack ----------


def test_stack_push_pop_peek():
    stack = ex.Stack()
    assert stack.is_empty()
    assert len(stack) == 0
    stack.push(1)
    stack.push(2)
    assert len(stack) == 2
    assert stack.peek() == 2
    assert stack.pop() == 2
    assert stack.pop() == 1
    assert stack.is_empty()


def test_stack_empty_errors():
    stack = ex.Stack()
    with pytest.raises(IndexError):
        stack.pop()
    with pytest.raises(IndexError):
        stack.peek()


def test_stacks_are_independent():
    first = ex.Stack()
    second = ex.Stack()
    first.push("x")
    assert second.is_empty()


def test_stack_is_generic():
    assert len(ex.Stack.__type_params__) == 1
    (t,) = ex.Stack.__type_params__
    assert get_type_hints(ex.Stack.push) == {"item": t, "return": type(None)}
    assert get_type_hints(ex.Stack.pop) == {"return": t}
    assert get_type_hints(ex.Stack.peek) == {"return": t}
    assert get_type_hints(ex.Stack.is_empty) == {"return": bool}
    assert get_type_hints(ex.Stack.__len__) == {"return": int}


def test_stack_can_be_parameterised():
    stack = ex.Stack[int]()
    stack.push(5)
    assert stack.pop() == 5


# ---------- HasArea and total_area ----------


def test_has_area_is_runtime_protocol():
    assert getattr(ex.HasArea, "_is_protocol", False)
    assert isinstance(Square(2), ex.HasArea)
    assert not isinstance(Blob(), ex.HasArea)


def test_total_area():
    assert ex.total_area([Square(2), Square(3)]) == 13.0
    assert ex.total_area([]) == 0.0
    assert isinstance(ex.total_area([Square(1)]), float)


def test_total_area_hints():
    assert get_type_hints(ex.total_area) == {
        "shapes": collections.abc.Iterable[ex.HasArea],
        "return": float,
    }
