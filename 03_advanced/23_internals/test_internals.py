import gc

import pytest

from tools.loader import load

ex = load(__file__)


class Session:
    """A class whose instances can be weakly referenced."""


# ---------- same_object ----------


def test_same_object():
    items = [1]
    assert ex.same_object(items, items) is True
    assert ex.same_object([1], [1]) is False
    assert ex.same_object(None, None) is True


# ---------- is_hashable ----------


@pytest.mark.parametrize("value", [1, "a", (1, 2), frozenset({1}), None, 1.5])
def test_is_hashable_true(value):
    assert ex.is_hashable(value) is True


@pytest.mark.parametrize("value", [[1], {"a": 1}, {1}, (1, [2])])
def test_is_hashable_false(value):
    assert ex.is_hashable(value) is False


# ---------- independent_copy ----------


def test_independent_copy():
    nested = {"a": [1, [2, 3]], "b": {"c": [4]}}
    result = ex.independent_copy(nested)
    assert result == nested
    result["a"][1].append(99)
    result["b"]["c"].clear()
    assert nested == {"a": [1, [2, 3]], "b": {"c": [4]}}


# ---------- Vector2D ----------


def test_vector_repr_and_eq():
    assert repr(ex.Vector2D(1, 2)) == "Vector2D(1, 2)"
    assert ex.Vector2D(1, 2) == ex.Vector2D(1, 2)
    assert ex.Vector2D(1, 2) != ex.Vector2D(2, 1)
    assert ex.Vector2D(1, 2) != (1, 2)


def test_vector_hash():
    assert hash(ex.Vector2D(1, 2)) == hash(ex.Vector2D(1, 2))
    assert len({ex.Vector2D(1, 2), ex.Vector2D(1, 2), ex.Vector2D(0, 0)}) == 2


def test_vector_arithmetic():
    v, w = ex.Vector2D(1, 2), ex.Vector2D(3, 5)
    assert v + w == ex.Vector2D(4, 7)
    assert w - v == ex.Vector2D(2, 3)
    assert v * 3 == ex.Vector2D(3, 6)
    assert 3 * v == ex.Vector2D(3, 6)
    assert v * 0.5 == ex.Vector2D(0.5, 1.0)


def test_vector_abs_bool_iter():
    assert abs(ex.Vector2D(3, 4)) == pytest.approx(5)
    assert bool(ex.Vector2D(0, 0)) is False
    assert bool(ex.Vector2D(0, 1)) is True
    x, y = ex.Vector2D(7, 8)
    assert (x, y) == (7, 8)


def test_vector_unsupported_types():
    with pytest.raises(TypeError):
        ex.Vector2D(1, 2) + 5
    with pytest.raises(TypeError):
        ex.Vector2D(1, 2) * "a"


def test_vector_uses_slots():
    v = ex.Vector2D(1, 2)
    assert not hasattr(v, "__dict__")
    with pytest.raises(AttributeError):
        v.z = 3


# ---------- Playlist ----------


def test_playlist_sequence():
    p = ex.Playlist(iter(["a", "b", "c", "d"]))
    assert len(p) == 4
    assert p[0] == "a"
    assert p[-1] == "d"
    assert "b" in p
    assert "z" not in p
    assert list(p) == ["a", "b", "c", "d"]


def test_playlist_slice_returns_playlist():
    p = ex.Playlist(["a", "b", "c", "d"])
    part = p[1:3]
    assert isinstance(part, ex.Playlist)
    assert part == ex.Playlist(["b", "c"])
    assert repr(part) == "Playlist(['b', 'c'])"


def test_playlist_index_error():
    with pytest.raises(IndexError):
        ex.Playlist(["a"])[5]


def test_playlist_copies_input():
    songs = ["a"]
    p = ex.Playlist(songs)
    songs.append("b")
    assert len(p) == 1


def test_playlist_equality():
    assert ex.Playlist(["a", "b"]) == ex.Playlist(["a", "b"])
    assert ex.Playlist(["a", "b"]) != ex.Playlist(["b", "a"])


# ---------- Version ----------


@pytest.mark.parametrize(
    ("smaller", "bigger"),
    [("1.9", "1.10"), ("1.2", "1.2.1"), ("0.9.9", "1"), ("2.0.0", "10.0")],
)
def test_version_ordering(smaller, bigger):
    assert ex.Version(smaller) < ex.Version(bigger)
    assert ex.Version(bigger) > ex.Version(smaller)
    assert ex.Version(smaller) <= ex.Version(bigger)
    assert ex.Version(bigger) >= ex.Version(smaller)
    assert ex.Version(smaller) != ex.Version(bigger)


def test_version_equal_with_trailing_zeros():
    assert ex.Version("1.2") == ex.Version("1.2.0")
    assert hash(ex.Version("1.2")) == hash(ex.Version("1.2.0"))
    assert ex.Version("1.2") <= ex.Version("1.2.0")


def test_version_sorting():
    texts = ["1.10", "1.2", "1.9.1", "0.1"]
    assert [str(v) for v in sorted(ex.Version(t) for t in texts)] == [
        "0.1",
        "1.2",
        "1.9.1",
        "1.10",
    ]


def test_version_str_and_repr():
    assert str(ex.Version("1.10.2")) == "1.10.2"
    assert repr(ex.Version("1.10.2")) == "Version('1.10.2')"


@pytest.mark.parametrize("text", ["", "1..2", "1.a", "v1"])
def test_version_invalid(text):
    with pytest.raises(ValueError):
        ex.Version(text)


def test_version_compare_other_type():
    assert ex.Version("1") != "1"
    with pytest.raises(TypeError):
        _ = ex.Version("1") < "2"


# ---------- Matrix ----------


def test_matrix_basics():
    m = ex.Matrix([[1, 2, 3], [4, 5, 6]])
    assert m.shape == (2, 3)
    assert m[0, 0] == 1
    assert m[1, 2] == 6
    assert repr(ex.Matrix([[1, 2], [3, 4]])) == "Matrix([[1, 2], [3, 4]])"


def test_matrix_multiply():
    a = ex.Matrix([[1, 2], [3, 4]])
    assert a @ ex.Matrix([[5], [6]]) == ex.Matrix([[17], [39]])
    identity = ex.Matrix([[1, 0], [0, 1]])
    assert a @ identity == a
    assert ex.Matrix([[1, 2, 3]]) @ ex.Matrix([[1], [1], [1]]) == ex.Matrix([[6]])


def test_matrix_multiply_wrong_shape():
    with pytest.raises(ValueError):
        ex.Matrix([[1, 2]]) @ ex.Matrix([[1, 2]])


@pytest.mark.parametrize("rows", [[], [[]], [[1, 2], [3]]])
def test_matrix_invalid(rows):
    with pytest.raises(ValueError):
        ex.Matrix(rows)


def test_matrix_equality():
    assert ex.Matrix([[1]]) == ex.Matrix([[1]])
    assert ex.Matrix([[1]]) != ex.Matrix([[2]])
    assert ex.Matrix([[1]]) != [[1]]


# ---------- Registry ----------


def test_registry_get_and_names():
    registry = ex.Registry()
    a, b = Session(), Session()
    registry.register("b", b)
    registry.register("a", a)
    assert registry.get("a") is a
    assert registry.get("missing") is None
    assert registry.names() == ["a", "b"]
    assert len(registry) == 2


def test_registry_does_not_keep_objects_alive():
    registry = ex.Registry()
    session = Session()
    registry.register("s", session)
    del session
    gc.collect()
    assert registry.get("s") is None
    assert registry.names() == []
    assert len(registry) == 0
