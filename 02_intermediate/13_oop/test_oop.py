import dataclasses
import math

import pytest

from tools.loader import load

ex = load(__file__)


# ---------- Rectangle ----------


@pytest.mark.parametrize(
    ("width", "height", "area", "perimeter"),
    [(3, 4, 12, 14), (1, 1, 1, 4), (0, 5, 0, 10), (2.5, 2, 5.0, 9.0)],
)
def test_rectangle(width, height, area, perimeter):
    rectangle = ex.Rectangle(width, height)
    assert rectangle.area() == area
    assert rectangle.perimeter() == perimeter


# ---------- BankAccount ----------


def test_bank_account_defaults():
    account = ex.BankAccount("Ana")
    assert account.owner == "Ana"
    assert account.balance == 0


def test_bank_account_deposit_and_withdraw():
    account = ex.BankAccount("Ana", 100)
    assert account.deposit(50) == 150
    assert account.withdraw(30) == 120
    assert account.balance == 120


def test_bank_account_withdraw_everything():
    account = ex.BankAccount("Ana", 100)
    assert account.withdraw(100) == 0


@pytest.mark.parametrize("amount", [0, -5])
def test_bank_account_invalid_amounts(amount):
    account = ex.BankAccount("Ana", 100)
    with pytest.raises(ValueError):
        account.deposit(amount)
    with pytest.raises(ValueError):
        account.withdraw(amount)
    assert account.balance == 100


def test_bank_account_overdraw():
    account = ex.BankAccount("Ana", 100)
    with pytest.raises(ValueError):
        account.withdraw(101)
    assert account.balance == 100


def test_bank_account_balance_is_read_only():
    account = ex.BankAccount("Ana", 100)
    with pytest.raises(AttributeError):
        account.balance = 1_000_000


def test_bank_account_repr():
    assert repr(ex.BankAccount("Ana", 100)) == "BankAccount('Ana', 100)"


# ---------- Temperature ----------


def test_temperature_fahrenheit():
    assert ex.Temperature(100).fahrenheit == pytest.approx(212)
    assert ex.Temperature(-40).fahrenheit == pytest.approx(-40)


def test_temperature_set_celsius():
    temp = ex.Temperature(0)
    temp.celsius = 37
    assert temp.fahrenheit == pytest.approx(98.6)


def test_temperature_set_fahrenheit():
    temp = ex.Temperature(0)
    temp.fahrenheit = 212
    assert temp.celsius == pytest.approx(100)


def test_temperature_absolute_zero_is_allowed():
    assert ex.Temperature(-273.15).celsius == -273.15


def test_temperature_below_absolute_zero():
    with pytest.raises(ValueError):
        ex.Temperature(-274)
    temp = ex.Temperature(0)
    with pytest.raises(ValueError):
        temp.celsius = -300
    with pytest.raises(ValueError):
        temp.fahrenheit = -500
    assert temp.celsius == 0


# ---------- Animals ----------


def test_dog_and_cat():
    assert ex.Dog("Rex").describe() == "Rex says Woof"
    assert ex.Cat("Tom").describe() == "Tom says Meow"


def test_animals_are_animals():
    assert isinstance(ex.Dog("Rex"), ex.Animal)
    assert isinstance(ex.Cat("Tom"), ex.Animal)
    assert ex.Dog("Rex").name == "Rex"


def test_animal_speak_not_implemented():
    with pytest.raises(NotImplementedError):
        ex.Animal("Thing").speak()


# ---------- Point ----------


def test_point_is_dataclass():
    assert dataclasses.is_dataclass(ex.Point)
    assert [f.name for f in dataclasses.fields(ex.Point)] == ["x", "y"]


def test_point_distance():
    assert ex.Point(0, 0).distance_to(ex.Point(3, 4)) == pytest.approx(5)
    assert ex.Point(1, 1).distance_to(ex.Point(1, 1)) == 0


def test_point_equality_and_repr():
    assert ex.Point(1, 2) == ex.Point(1, 2)
    assert repr(ex.Point(1, 2)) == "Point(x=1, y=2)"


def test_point_is_frozen():
    point = ex.Point(1, 2)
    with pytest.raises(dataclasses.FrozenInstanceError):
        point.x = 5


def test_point_origin():
    assert ex.Point.origin() == ex.Point(0, 0)


def test_point_is_hashable():
    assert len({ex.Point(1, 2), ex.Point(1, 2)}) == 1


# ---------- Inventory ----------


def test_inventory_add_and_count():
    inv = ex.Inventory()
    inv.add("apple", 3)
    inv.add("apple")
    inv.add("pear", 2)
    assert inv.count("apple") == 4
    assert inv.count("pear") == 2
    assert inv.count("kiwi") == 0
    assert inv.total_items() == 6
    assert len(inv) == 2


def test_inventory_remove():
    inv = ex.Inventory()
    inv.add("apple", 3)
    inv.remove("apple", 2)
    assert inv.count("apple") == 1
    inv.remove("apple")
    assert inv.count("apple") == 0
    assert len(inv) == 0


def test_inventory_errors():
    inv = ex.Inventory()
    with pytest.raises(ValueError):
        inv.add("apple", 0)
    with pytest.raises(KeyError):
        inv.remove("apple")
    inv.add("apple", 1)
    with pytest.raises(ValueError):
        inv.remove("apple", 2)
    with pytest.raises(ValueError):
        inv.remove("apple", -1)
    assert inv.count("apple") == 1


def test_inventories_are_independent():
    first = ex.Inventory()
    second = ex.Inventory()
    first.add("apple")
    assert second.count("apple") == 0


# ---------- Shapes ----------


def test_shape_is_abstract():
    with pytest.raises(TypeError):
        ex.Shape()


def test_circle_and_square():
    assert ex.Circle(1).area() == pytest.approx(math.pi)
    assert ex.Square(3).area() == 9
    assert isinstance(ex.Circle(1), ex.Shape)


def test_shape_describe():
    assert ex.Circle(1).describe() == "Circle with area 3.14"
    assert ex.Square(2).describe() == "Square with area 4.00"


def test_total_area():
    assert ex.total_area([ex.Square(2), ex.Square(3)]) == 13
    assert ex.total_area([]) == 0
    assert ex.total_area([ex.Circle(1), ex.Square(1)]) == pytest.approx(math.pi + 1)


# ---------- Money ----------


@pytest.mark.parametrize(
    ("cents", "currency", "text"),
    [(1250, "EUR", "12.50 EUR"), (5, "USD", "0.05 USD"), (0, "GBP", "0.00 GBP")],
)
def test_money_str(cents, currency, text):
    assert str(ex.Money(cents, currency)) == text


def test_money_add():
    assert ex.Money(1250, "EUR") + ex.Money(5, "EUR") == ex.Money(1255, "EUR")


def test_money_add_different_currency():
    with pytest.raises(ValueError):
        ex.Money(100, "EUR") + ex.Money(100, "USD")


def test_money_add_number_fails():
    with pytest.raises(TypeError):
        ex.Money(100, "EUR") + 5


def test_money_is_frozen():
    money = ex.Money(100, "EUR")
    with pytest.raises(dataclasses.FrozenInstanceError):
        money.cents = 1


@pytest.mark.parametrize(
    ("text", "cents", "currency"),
    [
        ("12.50 EUR", 1250, "EUR"),
        ("3 USD", 300, "USD"),
        ("0.05 GBP", 5, "GBP"),
        ("7.5 EUR", 750, "EUR"),
        ("  10.00   JPY ", 1000, "JPY"),
    ],
)
def test_money_from_string(text, cents, currency):
    assert ex.Money.from_string(text) == ex.Money(cents, currency)


@pytest.mark.parametrize(
    "text", ["12.505 EUR", "abc EUR", "12.50", "", "1.x EUR", "-5 EUR", "1 2 EUR"]
)
def test_money_from_string_invalid(text):
    with pytest.raises(ValueError):
        ex.Money.from_string(text)
