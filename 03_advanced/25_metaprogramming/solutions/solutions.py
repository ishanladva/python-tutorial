"""Solutions for topic 25: Metaprogramming.

Try the exercises yourself before you read these.
"""

from typing import Any, ClassVar

# ---------- Easy ----------


def make_class(name: str, attributes: dict[str, Any]) -> type:
    """Create a new class with type()."""
    # Copy the dict, so later changes to `attributes` do not affect the class.
    return type(name, (object,), dict(attributes))


_MISSING = object()


def get_nested_attr(obj: object, path: str, default: Any = None) -> Any:
    """Follow a dotted path of attributes."""
    if not path:
        return obj
    current: Any = obj
    for name in path.split("."):
        current = getattr(current, name, _MISSING)
        if current is _MISSING:
            return default
    return current


def public_attributes(obj: object) -> list[str]:
    """Return the sorted public instance attribute names."""
    return sorted(name for name in vars(obj) if not name.startswith("_"))


# ---------- Medium ----------


class Positive:
    """A descriptor for attributes that must be positive numbers."""

    def __set_name__(self, owner: type, name: str) -> None:
        self.name = name

    def __get__(self, instance: object, owner: type | None = None) -> Any:
        if instance is None:
            return self  # accessed on the class itself
        try:
            return instance.__dict__[self.name]
        except KeyError:
            raise AttributeError(self.name) from None

    def __set__(self, instance: object, value: Any) -> None:
        if isinstance(value, bool) or not isinstance(value, int | float):
            raise TypeError(f"{self.name} must be a number")
        if value <= 0:
            raise ValueError(f"{self.name} must be positive, got {value}")
        # Store on the instance, not on the descriptor (which is shared).
        instance.__dict__[self.name] = value


def add_repr(cls: type) -> type:
    """Class decorator: add a __repr__ built from the instance attributes."""

    def generated_repr(self: Any) -> str:
        fields = ", ".join(f"{key}={value!r}" for key, value in vars(self).items())
        return f"{type(self).__name__}({fields})"

    cls.__repr__ = generated_repr  # type: ignore[assignment,method-assign]
    return cls


class AttrDict(dict[str, Any]):
    """A dict whose keys can also be used as attributes."""

    def __getattr__(self, name: str) -> Any:
        # Only called when normal attribute lookup fails.
        try:
            return self[name]
        except KeyError:
            raise AttributeError(name) from None

    def __setattr__(self, name: str, value: Any) -> None:
        self[name] = value

    def __delattr__(self, name: str) -> None:
        try:
            del self[name]
        except KeyError:
            raise AttributeError(name) from None


# ---------- Hard ----------


class PluginBase:
    """Base class that registers every subclass by name."""

    registry: ClassVar[dict[str, type["PluginBase"]]] = {}
    plugin_name: ClassVar[str]

    def __init_subclass__(cls, *, name: str, **kwargs: Any) -> None:
        super().__init_subclass__(**kwargs)
        if name in PluginBase.registry:
            raise ValueError(f"plugin name {name!r} is already registered")
        cls.plugin_name = name
        PluginBase.registry[name] = cls

    @classmethod
    def create(cls, name: str, *args: Any, **kwargs: Any) -> "PluginBase":
        try:
            plugin_class = PluginBase.registry[name]
        except KeyError:
            raise ValueError(f"unknown plugin {name!r}") from None
        return plugin_class(*args, **kwargs)


class SingletonMeta(type):
    """A metaclass that allows only one instance per class."""

    _instances: ClassVar[dict[type, Any]] = {}

    def __call__(cls, *args: Any, **kwargs: Any) -> Any:
        # type.__call__ runs __new__ and __init__; do it only the first time.
        if cls not in SingletonMeta._instances:
            SingletonMeta._instances[cls] = super().__call__(*args, **kwargs)
        return SingletonMeta._instances[cls]
