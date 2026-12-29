import uuid
from types import SimpleNamespace

import pytest

from tools.loader import load

ex = load(__file__)


def unique(prefix: str) -> str:
    return f"{prefix}-{uuid.uuid4().hex[:8]}"


# ---------- make_class ----------


def test_make_class():
    point_class = ex.make_class("Point", {"x": 0, "y": 5})
    assert isinstance(point_class, type)
    assert point_class.__name__ == "Point"
    point = point_class()
    assert (point.x, point.y) == (0, 5)


def test_make_class_with_method():
    def hello(self):
        return f"hi from {type(self).__name__}"

    greeter = ex.make_class("Greeter", {"hello": hello})
    assert greeter().hello() == "hi from Greeter"


def test_make_class_copies_attributes():
    attributes = {"x": 1}
    made = ex.make_class("Thing", attributes)
    attributes["x"] = 2
    assert made.x == 1


# ---------- get_nested_attr ----------


ORDER = SimpleNamespace(
    customer=SimpleNamespace(name="Ana", address=SimpleNamespace(city="Rome")),
    total=0,
)


@pytest.mark.parametrize(
    ("path", "expected"),
    [("customer.name", "Ana"), ("customer.address.city", "Rome"), ("total", 0)],
)
def test_get_nested_attr(path, expected):
    assert ex.get_nested_attr(ORDER, path) == expected


def test_get_nested_attr_missing():
    assert ex.get_nested_attr(ORDER, "customer.phone") is None
    assert ex.get_nested_attr(ORDER, "customer.phone.number", "n/a") == "n/a"


def test_get_nested_attr_empty_path():
    assert ex.get_nested_attr(ORDER, "") is ORDER


def test_get_nested_attr_value_none_is_not_missing():
    obj = SimpleNamespace(value=None, inner=SimpleNamespace(value=0))
    assert ex.get_nested_attr(obj, "value", "default") is None
    assert ex.get_nested_attr(obj, "inner.value", "default") == 0


# ---------- public_attributes ----------


def test_public_attributes():
    obj = SimpleNamespace(name="Ana", age=30, _secret="x", __very=1)
    assert ex.public_attributes(obj) == ["age", "name"]


def test_public_attributes_empty():
    assert ex.public_attributes(SimpleNamespace()) == []


# ---------- Positive ----------


def make_product_class():
    class Product:
        price = ex.Positive()
        quantity = ex.Positive()

        def __init__(self, price, quantity):
            self.price = price
            self.quantity = quantity

    return Product


def test_positive_valid_values():
    assert hasattr(ex.Positive, "__set__"), "Positive must be a data descriptor"
    product_class = make_product_class()
    product = product_class(9.99, 3)
    assert product.price == 9.99
    assert product.quantity == 3
    assert product.__dict__ == {"price": 9.99, "quantity": 3}


def test_positive_values_are_per_instance():
    assert hasattr(ex.Positive, "__get__"), "Positive must be a descriptor"
    product_class = make_product_class()
    first = product_class(1, 1)
    second = product_class(2, 2)
    assert (first.price, second.price) == (1, 2)


@pytest.mark.parametrize("value", [0, -1, -0.5])
def test_positive_rejects_non_positive(value):
    product_class = make_product_class()
    with pytest.raises(ValueError):
        product_class(value, 1)


@pytest.mark.parametrize("value", ["5", None, True, [1]])
def test_positive_rejects_non_numbers(value):
    product_class = make_product_class()
    with pytest.raises(TypeError):
        product_class(value, 1)


def test_positive_unset_and_class_access():
    product_class = make_product_class()
    product = product_class.__new__(product_class)
    with pytest.raises(AttributeError):
        _ = product.price
    assert isinstance(product_class.price, ex.Positive)


# ---------- add_repr ----------


def test_add_repr():
    @ex.add_repr
    class User:
        def __init__(self, name, age):
            self.name = name
            self.age = age

    assert repr(User("Ana", 30)) == "User(name='Ana', age=30)"
    assert User.__name__ == "User"


def test_add_repr_no_attributes_and_subclass():
    @ex.add_repr
    class Empty:
        pass

    class Child(Empty):
        def __init__(self):
            self.x = [1]

    assert repr(Empty()) == "Empty()"
    assert repr(Child()) == "Child(x=[1])"


# ---------- AttrDict ----------


def test_attr_dict_get_set_delete():
    data = ex.AttrDict(a=1)
    assert data.a == 1
    data.b = 2
    assert data == {"a": 1, "b": 2}
    del data.a
    assert data == {"b": 2}
    assert isinstance(data, dict)


def test_attr_dict_missing():
    data = ex.AttrDict(present=1)
    assert data.present == 1
    with pytest.raises(AttributeError):
        _ = data.missing
    with pytest.raises(AttributeError):
        del data.nope
    assert getattr(data, "missing", "default") == "default"


def test_attr_dict_methods_still_work():
    data = ex.AttrDict(x=1)
    data.z = 5
    assert data["z"] == 5
    assert list(data.keys()) == ["x", "z"]
    assert data.get("y", 0) == 0


# ---------- PluginBase ----------


def test_plugin_registration_and_create():
    name = unique("upper")

    class Upper(ex.PluginBase, name=name):
        def __init__(self, suffix=""):
            self.suffix = suffix

        def run(self, text):
            return text.upper() + self.suffix

    assert ex.PluginBase.registry[name] is Upper
    assert Upper.plugin_name == name
    plugin = ex.PluginBase.create(name, suffix="!")
    assert isinstance(plugin, Upper)
    assert plugin.run("hi") == "HI!"


def test_plugin_duplicate_name():
    name = unique("dup")

    class First(ex.PluginBase, name=name):
        pass

    with pytest.raises(ValueError):

        class Second(ex.PluginBase, name=name):
            pass

    assert ex.PluginBase.registry[name] is First


def test_plugin_unknown_name():
    with pytest.raises(ValueError):
        ex.PluginBase.create(unique("missing"))


def test_plugin_name_is_required():
    with pytest.raises(TypeError):

        class NoName(ex.PluginBase):
            pass


# ---------- SingletonMeta ----------


def test_singleton_same_instance_and_init_once():
    calls = []

    class Config(metaclass=ex.SingletonMeta):
        def __init__(self, value=0):
            calls.append(value)
            self.value = value

    first = Config(1)
    second = Config(2)
    assert first is second
    assert first.value == 1
    assert calls == [1]


def test_singleton_per_class():
    class A(metaclass=ex.SingletonMeta):
        pass

    class B(metaclass=ex.SingletonMeta):
        pass

    assert A() is A()
    assert A() is not B()
    assert isinstance(B(), B)
