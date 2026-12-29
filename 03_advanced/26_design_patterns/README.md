# 26 Design Patterns

## What it is

A **design pattern** is a proven, reusable solution to a common design
problem, with a name. Many patterns were collected in the 1994 book *Design
Patterns* by the "Gang of Four" (GoF), written for languages such as C++
and Java.

Python has first-class functions, duck typing, modules and decorators, so
many patterns become much simpler, or disappear entirely. This topic shows
the most useful patterns **in a Python style**.

## Why it matters

Patterns give developers a shared vocabulary ("let's use a strategy here"),
and they help you structure code so it is easy to extend and test. Knowing
the Pythonic versions keeps you from writing Java-style code in Python.

## Strategy: swap an algorithm

**Problem:** you need interchangeable ways to do one thing (pricing rules,
sorting rules, compression methods).

**Python style:** pass a function.

```python
from collections.abc import Callable

type Discount = Callable[[float], float]


def no_discount(price: float) -> float:
    return price


def percent_off(percent: float) -> Discount:
    def apply(price: float) -> float:
        return round(price * (1 - percent / 100), 2)
    return apply


def checkout(prices: list[float], discount: Discount = no_discount) -> float:
    return round(sum(discount(p) for p in prices), 2)


checkout([10, 20], percent_off(10))   # 27.0
```

No `Strategy` base class needed. `sorted(key=...)` is the strategy pattern
too.

## Factory: create objects by name

**Problem:** the code that needs an object should not know which concrete
class to create (for example, a shape chosen in a config file).

**Python style:** a dictionary from names to classes (classes are callable).

```python
SHAPES = {"circle": Circle, "square": Square}


def create_shape(kind: str, **options: float) -> Shape:
    try:
        return SHAPES[kind](**options)
    except KeyError:
        raise ValueError(f"unknown shape {kind!r}") from None
```

A `@classmethod` alternative constructor (`Date.from_string`, topic 13) is a
small factory too.

## Singleton: exactly one instance

**Python style:** a **module** is already a singleton: it is imported once
and shared. Put shared state in a module, or create one instance at module
level:

```python
# settings.py
DEBUG = False
settings = Settings()   # import settings.settings everywhere
```

The metaclass version (topic 25) works, but singletons are global state and
make testing harder. Prefer passing objects in (dependency injection,
below).

## Observer: notify subscribers

**Problem:** when something happens, several other parts of the program must
react, but the sender should not know who they are.

**Python style:** keep a list of callbacks.

```python
from collections import defaultdict


class EventBus:
    def __init__(self) -> None:
        self._handlers: defaultdict[str, list[Callable[..., None]]] = defaultdict(list)

    def subscribe(self, event: str, handler: Callable[..., None]) -> None:
        self._handlers[event].append(handler)

    def publish(self, event: str, *args: object) -> None:
        for handler in self._handlers[event]:
            handler(*args)


bus = EventBus()
bus.subscribe("order_paid", lambda order_id: print("send receipt", order_id))
bus.subscribe("order_paid", lambda order_id: print("update stock", order_id))
bus.publish("order_paid", 42)
```

## Decorator: add behaviour around an object

The GoF decorator wraps an object to add behaviour. In Python, function
decorators (topic 17) cover most cases: logging, caching, retries, timing.

## Adapter: make an interface fit

**Problem:** a class has the right behaviour but the wrong interface, for
example an old library or a third-party API.

```python
class LegacyThermometer:
    def get_fahrenheit(self) -> float:
        return 98.6


class ThermometerAdapter:
    """Gives a LegacyThermometer the read_celsius() interface."""

    def __init__(self, legacy: LegacyThermometer) -> None:
        self._legacy = legacy

    def read_celsius(self) -> float:
        return round((self._legacy.get_fahrenheit() - 32) * 5 / 9, 1)
```

With a `Protocol` (topic 18), the rest of the code only depends on
"something with `read_celsius()`".

## Command: actions as objects, with undo

**Problem:** you want to queue, log or undo actions.

Store each action together with the information needed to reverse it:

```python
class Editor:
    def __init__(self) -> None:
        self.text = ""
        self._undo: list[Callable[[], None]] = []

    def insert(self, words: str) -> None:
        self.text += words
        self._undo.append(lambda: self._remove(len(words)))

    def _remove(self, count: int) -> None:
        self.text = self.text[:-count]

    def undo(self) -> None:
        if self._undo:
            self._undo.pop()()
```

## Builder: build complex objects step by step

**Python style:** keyword arguments with defaults often replace builders.
For step-by-step construction, use **method chaining**: each method returns
`self`.

```python
query = (
    QueryBuilder()
    .select("name", "email")
    .from_("users")
    .where("active = 1")
    .order_by("name")
    .limit(10)
    .build()
)
```

## Iterator

Built into the language: generators and `__iter__` (topic 16).

## State: behaviour depends on state

**Problem:** an object behaves differently depending on its state, and only
some state changes are allowed (an order can be shipped only after it is
paid).

**Python style:** a table of allowed transitions.

```python
TRANSITIONS = {
    "pending": {"paid", "cancelled"},
    "paid": {"shipped", "cancelled"},
    "shipped": {"delivered"},
}


def move(current: str, target: str) -> str:
    if target not in TRANSITIONS.get(current, set()):
        raise ValueError(f"cannot go from {current} to {target}")
    return target
```

This is also called a **finite state machine**.

## Dependency injection

**Problem:** a class creates its own database connection or HTTP client,
which makes it hard to test or reconfigure.

**Python style:** pass dependencies in as arguments.

```python
class SignupService:
    def __init__(self, repository: UserRepository, mailer: Mailer) -> None:
        self.repository = repository
        self.mailer = mailer
```

In tests, pass a fake repository and a fake mailer. No framework required.

## Composition over inheritance

Most patterns above use **composition**: objects hold other objects or
functions. Prefer it to deep inheritance trees, which are rigid and hard to
change (topic 13).

## Common mistakes

- **Using patterns for their own sake.** A pattern should solve a real
  problem you have now.
- **Java-style boilerplate**: one-method classes and abstract base classes
  where a function would do.
- **Singletons everywhere.** Hidden global state makes testing hard.
- **Observers that are never unsubscribed**, which keeps objects alive and
  causes surprising calls.

## Best practices

- Start simple; introduce a pattern when the code asks for it (for example,
  when you add the third `if kind == ...` branch).
- Prefer functions, modules and composition.
- Name things after the pattern when it helps readers: `create_shape`,
  `EventBus`, `ThermometerAdapter`.
- Inject dependencies so code is easy to test.

## Exercises

Open [exercises.py](exercises.py). Check your work with:

```bash
pytest 03_advanced/26_design_patterns
```

## Interview questions

1. **How is the strategy pattern usually implemented in Python?**
   By passing a function (or any callable) as an argument, instead of
   defining a strategy interface and one class per strategy.

2. **What is the observer pattern?**
   A subject keeps a list of subscribers (callbacks) and notifies them when
   an event happens, so the subject does not depend on who reacts.

3. **Why are singletons often discouraged?**
   They are global state: they hide dependencies, make tests interfere with
   each other and are hard to replace. In Python, a module or dependency
   injection is usually better.

4. **What is the difference between an adapter and a decorator?**
   An adapter changes an object's interface to the one clients expect. A
   decorator keeps the same interface and adds behaviour.

5. **What is dependency injection?**
   Giving an object its dependencies from outside (usually as constructor
   arguments) instead of creating them inside. It makes code flexible and
   easy to test with fakes.

## Summary

- Patterns are named solutions to recurring design problems.
- Python simplifies them: strategies are functions, factories are dicts,
  singletons are modules, decorators are built in.
- Observer, adapter, command, builder and state are still useful, in a
  lightweight form.
- Prefer composition and dependency injection.
