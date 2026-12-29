import pytest

from tools.loader import load

ex = load(__file__)


# ---------- percent_off ----------


@pytest.mark.parametrize(
    ("percent", "price", "expected"),
    [(25, 80, 60.0), (0, 19.99, 19.99), (100, 50, 0.0), (10, 9.99, 8.99)],
)
def test_percent_off(percent, price, expected):
    assert ex.percent_off(percent)(price) == expected


@pytest.mark.parametrize("percent", [-1, 101])
def test_percent_off_invalid(percent):
    with pytest.raises(ValueError):
        ex.percent_off(percent)


def test_percent_off_strategies_are_independent():
    ten, half = ex.percent_off(10), ex.percent_off(50)
    assert (ten(100), half(100)) == (90.0, 50.0)


# ---------- create_shape ----------


def test_create_shape():
    assert ex.create_shape("square", side=2) == ex.Square(side=2)
    circle = ex.create_shape("circle", radius=1)
    assert isinstance(circle, ex.Circle)
    assert circle.radius == 1


def test_create_shape_unknown():
    with pytest.raises(ValueError):
        ex.create_shape("hexagon", side=1)


# ---------- EventBus ----------


def test_event_bus_publish_in_order():
    bus = ex.EventBus()
    calls = []
    bus.subscribe(
        "paid", lambda order, total=0: calls.append(("receipt", order, total))
    )
    bus.subscribe("paid", lambda order, total=0: calls.append(("stock", order, total)))
    assert bus.publish("paid", 42, total=9.5) == 2
    assert calls == [("receipt", 42, 9.5), ("stock", 42, 9.5)]


def test_event_bus_unknown_event():
    assert ex.EventBus().publish("nothing") == 0


def test_event_bus_unsubscribe():
    bus = ex.EventBus()
    calls = []

    def handler():
        calls.append(1)

    bus.subscribe("e", handler)
    bus.unsubscribe("e", handler)
    bus.unsubscribe("e", handler)
    bus.unsubscribe("other", handler)
    assert bus.publish("e") == 0
    assert calls == []


def test_event_bus_events_are_separate():
    bus = ex.EventBus()
    calls = []
    bus.subscribe("a", lambda: calls.append("a"))
    bus.subscribe("b", lambda: calls.append("b"))
    bus.publish("b")
    assert calls == ["b"]


# ---------- Editor ----------


def test_editor_insert_delete():
    editor = ex.Editor()
    assert editor.text == ""
    editor.insert("Hello")
    editor.insert(", world")
    assert editor.text == "Hello, world"
    assert editor.delete(7) == ", world"
    assert editor.text == "Hello"
    assert editor.delete(99) == "Hello"
    assert editor.text == ""


def test_editor_undo_redo():
    editor = ex.Editor()
    editor.insert("ab")
    editor.insert("cd")
    editor.delete(3)
    assert editor.text == "a"
    assert editor.undo() is True
    assert editor.text == "abcd"
    assert editor.undo() is True
    assert editor.text == "ab"
    assert editor.redo() is True
    assert editor.text == "abcd"
    assert editor.redo() is True
    assert editor.text == "a"
    assert editor.redo() is False


def test_editor_nothing_to_undo():
    editor = ex.Editor()
    assert editor.undo() is False
    assert editor.redo() is False


def test_editor_new_action_clears_redo():
    editor = ex.Editor()
    editor.insert("one")
    editor.undo()
    editor.insert("two")
    assert editor.redo() is False
    assert editor.text == "two"


def test_editor_undo_everything():
    editor = ex.Editor()
    for word in ["a", "b", "c"]:
        editor.insert(word)
    while editor.undo():
        pass
    assert editor.text == ""


# ---------- QueryBuilder ----------


def test_query_builder_full():
    sql = (
        ex.QueryBuilder()
        .select("name", "age")
        .from_("users")
        .where("age > 18")
        .where("active = 1")
        .order_by("age", descending=True)
        .limit(5)
        .build()
    )
    assert sql == (
        "SELECT name, age FROM users WHERE age > 18 AND active = 1 "
        "ORDER BY age DESC LIMIT 5"
    )


def test_query_builder_minimal():
    assert ex.QueryBuilder().from_("items").build() == "SELECT * FROM items"


def test_query_builder_order_ascending():
    sql = ex.QueryBuilder().from_("t").order_by("name").build()
    assert sql == "SELECT * FROM t ORDER BY name"


def test_query_builder_returns_self():
    builder = ex.QueryBuilder()
    assert builder.select("a") is builder
    assert builder.from_("t") is builder
    assert builder.where("x") is builder
    assert builder.order_by("a") is builder
    assert builder.limit(1) is builder


def test_query_builder_errors():
    with pytest.raises(ValueError):
        ex.QueryBuilder().select("a").build()
    for bad in [0, -1, 2.5, True]:
        with pytest.raises(ValueError):
            ex.QueryBuilder().limit(bad)


# ---------- ThermometerAdapter ----------


@pytest.mark.parametrize(
    ("fahrenheit", "celsius"), [(212, 100.0), (32, 0.0), (98.6, 37.0), (-40, -40.0)]
)
def test_thermometer_adapter(fahrenheit, celsius):
    adapter = ex.ThermometerAdapter(ex.LegacyThermometer(fahrenheit))
    assert adapter.read_celsius() == celsius


# ---------- Observable ----------


def test_observable_notifies_changes():
    temperature = ex.Observable(20)
    seen = []
    temperature.subscribe(lambda old, new: seen.append((old, new)))
    temperature.value = 21
    temperature.value = 21
    temperature.value = 19
    assert temperature.value == 19
    assert seen == [(20, 21), (21, 19)]


def test_observable_unsubscribe():
    value = ex.Observable("a")
    first, second = [], []
    stop_first = value.subscribe(lambda old, new: first.append(new))
    value.subscribe(lambda old, new: second.append(new))
    value.value = "b"
    stop_first()
    stop_first()
    value.value = "c"
    assert first == ["b"]
    assert second == ["b", "c"]


# ---------- Order ----------


def test_order_happy_path():
    order = ex.Order()
    assert order.state == "pending"
    assert order.pay() is order
    order.ship().deliver()
    assert order.state == "delivered"
    assert order.history == ["pending", "paid", "shipped", "delivered"]


@pytest.mark.parametrize("steps", [[], ["pay"]])
def test_order_can_cancel_before_shipping(steps):
    order = ex.Order()
    for step in steps:
        getattr(order, step)()
    order.cancel()
    assert order.state == "cancelled"


@pytest.mark.parametrize(
    ("steps", "bad"),
    [
        ([], "ship"),
        ([], "deliver"),
        (["pay"], "pay"),
        (["pay", "ship"], "cancel"),
        (["pay", "ship", "deliver"], "cancel"),
        (["cancel"], "pay"),
    ],
)
def test_order_invalid_transitions(steps, bad):
    order = ex.Order()
    for step in steps:
        getattr(order, step)()
    before = list(order.history)
    with pytest.raises(ex.InvalidTransitionError):
        getattr(order, bad)()
    assert order.history == before
