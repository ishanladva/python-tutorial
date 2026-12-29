"""Example tests for examples.py in topic 19.

Run them with:
    pytest 02_intermediate/19_testing_logging/example_tests.py

This file does not start with "test_", so a plain "pytest" run skips it.
That keeps the main test run fast and avoids importing examples.py twice.
"""

import importlib.util
import logging
from pathlib import Path
from types import ModuleType
from unittest.mock import Mock

import pytest


@pytest.fixture(scope="module")
def shop() -> ModuleType:
    """Load examples.py as a module (its output is not important here)."""
    path = Path(__file__).parent / "examples.py"
    spec = importlib.util.spec_from_file_location("shop_examples", path)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


# Arrange, act, assert.
def test_total(shop: ModuleType) -> None:
    prices = [1.10, 2.20]
    result = shop.total(prices)
    assert result == 3.30


def test_total_empty(shop: ModuleType) -> None:
    assert shop.total([]) == 0


@pytest.mark.parametrize(
    ("price", "percent", "expected"),
    [(100, 10, 90), (80, 0, 80), (80, 100, 0), (19.99, 15, 16.99)],
)
def test_apply_discount(
    shop: ModuleType, price: float, percent: float, expected: float
) -> None:
    assert shop.apply_discount(price, percent) == pytest.approx(expected)


@pytest.mark.parametrize("percent", [-1, 101])
def test_apply_discount_invalid(shop: ModuleType, percent: float) -> None:
    with pytest.raises(ValueError, match="Invalid discount"):
        shop.apply_discount(10, percent)


def test_large_discount_logs_warning(
    shop: ModuleType, caplog: pytest.LogCaptureFixture
) -> None:
    shop.logger.setLevel(logging.DEBUG)
    with caplog.at_level(logging.WARNING, logger="shop"):
        shop.apply_discount(100, 60)
    assert "Large discount" in caplog.text
    assert caplog.records[0].levelname == "WARNING"


def test_capsys(capsys: pytest.CaptureFixture[str]) -> None:
    print("hello")
    assert capsys.readouterr().out == "hello\n"


def test_monkeypatch_env(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("SHOP_CURRENCY", "EUR")
    import os

    assert os.environ["SHOP_CURRENCY"] == "EUR"


def test_mock_records_calls() -> None:
    sender = Mock()
    sender.send("ana@example.com", "Welcome!")
    sender.send.assert_called_once_with("ana@example.com", "Welcome!")


def test_tmp_path(tmp_path: Path) -> None:
    file = tmp_path / "notes.txt"
    file.write_text("hi", encoding="utf-8")
    assert file.read_text(encoding="utf-8") == "hi"
