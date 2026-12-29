"""Exercises for topic 25: Metaprogramming.

Replace each "pass" with your answer, then run:
    pytest 03_advanced/25_metaprogramming
"""

from typing import Any, ClassVar  # noqa: F401 (you will need these)

# ---------- Easy ----------


def make_class(name: str, attributes: dict[str, Any]) -> type:
    """Create a new class with type(), with the given class attributes.

    Sample: Point = make_class("Point", {"x": 0, "y": 0}); Point().x -> 0
    """
    # Write your code here.
    pass


def get_nested_attr(obj: object, path: str, default: Any = None) -> Any:
    """Follow a dotted path of attributes, such as "user.address.city".

    Return default if any attribute on the way is missing. An empty path
    returns obj itself.

    Sample: get_nested_attr(order, "customer.name") -> "Ana"
    """
    # Write your code here.
    pass


def public_attributes(obj: object) -> list[str]:
    """Return the sorted names of the instance attributes that do not start
    with an underscore. Hint: vars(obj).

    Sample: an object with .name, .age and ._secret -> ["age", "name"]
    """
    # Write your code here.
    pass


# ---------- Medium ----------


class Positive:
    """A descriptor for attributes that must be positive numbers.

    Use __set_name__ to learn the attribute name, and store each value in
    the instance's __dict__ under that name.
        - Setting a bool or a non-number raises TypeError.
        - Setting a number <= 0 raises ValueError.
        - Reading an attribute that was never set raises AttributeError.
        - Reading it on the class (Product.price) returns the descriptor.

    Sample:
        class Product:
            price = Positive()
        Product().price = -1  -> ValueError
    """

    # Write your code here.
    pass


def add_repr(cls: type) -> type:
    """Class decorator: give the class a __repr__ built from its instance
    attributes, in the order they were set.

    Sample:
        @add_repr
        class User:
            def __init__(self, name, age): self.name = name; self.age = age
        repr(User("Ana", 30)) -> "User(name='Ana', age=30)"
    """
    # Write your code here.
    pass


class AttrDict(dict[str, Any]):
    """A dict whose keys can also be used as attributes.

    d = AttrDict(a=1)
        d.a          -> 1 (same as d["a"])
        d.b = 2      -> sets d["b"]
        del d.a      -> deletes d["a"]
        d.missing    -> AttributeError (not KeyError)
        del d.nope   -> AttributeError
    """

    # Write your code here.
    pass


# ---------- Hard ----------


class PluginBase:
    """Base class that registers every subclass by name.

    Subclasses are declared like: class Upper(PluginBase, name="upper").
    Use __init_subclass__(cls, *, name, **kwargs):
        - store the class in PluginBase.registry[name]
        - set cls.plugin_name = name
        - raise ValueError if the name is already registered
    PluginBase.create(name, *args, **kwargs) creates an instance of the
    registered class, or raises ValueError for an unknown name.
    """

    registry: ClassVar[dict[str, type["PluginBase"]]] = {}

    # Write your code here.


class SingletonMeta(type):
    """A metaclass that allows only one instance per class.

    The first call creates the instance (and runs __init__). Later calls
    return the same instance without running __init__ again. Each class
    that uses the metaclass has its own single instance.

    Sample:
        class Config(metaclass=SingletonMeta): ...
        Config() is Config() -> True
    """

    # Write your code here.
    pass
