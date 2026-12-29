import sqlite3
from collections.abc import Iterator

import pytest

from tools.loader import load

ex = load(__file__)


@pytest.fixture
def conn() -> Iterator[sqlite3.Connection]:
    connection = sqlite3.connect(":memory:")
    ex.create_schema(connection)
    yield connection
    connection.close()


@pytest.fixture
def people(conn: sqlite3.Connection) -> sqlite3.Connection:
    """A database with four users and some orders."""
    conn.executemany(
        "INSERT INTO users (id, name, email) VALUES (?, ?, ?)",
        [
            (1, "Ana", "ana@x.io"),
            (2, "Ben", "ben@x.io"),
            (3, "Cleo", "cleo@x.io"),
            (4, "Dan", "dan@x.io"),
        ],
    )
    conn.executemany(
        "INSERT INTO orders (user_id, amount) VALUES (?, ?)",
        [(1, 12.5), (1, 7.0), (2, 30.0), (4, 19.5)],
    )
    conn.commit()
    return conn


def count(conn: sqlite3.Connection, table: str) -> int:
    return conn.execute(f"SELECT COUNT(*) FROM {table}").fetchone()[0]


# ---------- create_schema ----------


def test_create_schema_tables(conn):
    tables = {
        name
        for (name,) in conn.execute(
            "SELECT name FROM sqlite_master WHERE type = 'table'"
        )
    }
    assert {"users", "orders"} <= tables


def test_create_schema_twice(conn):
    ex.create_schema(conn)


def test_create_schema_constraints(conn):
    with pytest.raises(sqlite3.IntegrityError):
        conn.execute("INSERT INTO users (name, email) VALUES (NULL, 'a@x.io')")
    conn.execute("INSERT INTO users (name, email) VALUES ('A', 'a@x.io')")
    with pytest.raises(sqlite3.IntegrityError):
        conn.execute("INSERT INTO users (name, email) VALUES ('B', 'a@x.io')")
    with pytest.raises(sqlite3.IntegrityError):
        conn.execute("INSERT INTO orders (user_id, amount) VALUES (1, 0)")


def test_create_schema_foreign_keys_on(conn):
    assert conn.execute("PRAGMA foreign_keys").fetchone()[0] == 1
    with pytest.raises(sqlite3.IntegrityError):
        conn.execute("INSERT INTO orders (user_id, amount) VALUES (99, 5)")


# ---------- add_user and get_user ----------


def test_add_and_get_user(conn):
    first = ex.add_user(conn, "Ana", "ana@x.io")
    second = ex.add_user(conn, "Ben", "ben@x.io")
    assert second == first + 1
    assert ex.get_user(conn, first) == {"id": first, "name": "Ana", "email": "ana@x.io"}


def test_add_user_is_committed(conn):
    ex.add_user(conn, "Ana", "ana@x.io")
    assert not conn.in_transaction


def test_add_user_duplicate_email(conn):
    ex.add_user(conn, "Ana", "ana@x.io")
    with pytest.raises(ValueError):
        ex.add_user(conn, "Other", "ana@x.io")
    assert count(conn, "users") == 1


def test_add_user_with_quotes(conn):
    user_id = ex.add_user(conn, "O'Brien", "ob@x.io")
    assert ex.get_user(conn, user_id)["name"] == "O'Brien"


def test_get_user_missing(conn):
    assert ex.get_user(conn, 42) is None


# ---------- find_users_by_name ----------


def names(users):
    return [user["name"] for user in users]


def test_find_users_by_name(people):
    assert names(ex.find_users_by_name(people, "an")) == ["Ana", "Dan"]
    assert names(ex.find_users_by_name(people, "AN")) == ["Ana", "Dan"]
    assert names(ex.find_users_by_name(people, "")) == ["Ana", "Ben", "Cleo", "Dan"]
    assert ex.find_users_by_name(people, "zzz") == []


def test_find_users_returns_dicts(people):
    assert ex.find_users_by_name(people, "Cleo") == [
        {"id": 3, "name": "Cleo", "email": "cleo@x.io"}
    ]


def test_find_users_wildcards_are_literal(people):
    people.execute("INSERT INTO users (name, email) VALUES ('100% Ana', 'p@x.io')")
    people.execute("INSERT INTO users (name, email) VALUES ('a_b', 'u@x.io')")
    assert names(ex.find_users_by_name(people, "%")) == ["100% Ana"]
    assert names(ex.find_users_by_name(people, "_")) == ["a_b"]


def test_find_users_sql_injection(people):
    assert ex.find_users_by_name(people, "' OR '1'='1") == []
    assert count(people, "users") == 4


# ---------- add_order ----------


def test_add_order(people):
    order_id = ex.add_order(people, 3, 9.99)
    row = people.execute(
        "SELECT user_id, amount FROM orders WHERE id = ?", (order_id,)
    ).fetchone()
    assert row == (3, 9.99)
    assert not people.in_transaction


@pytest.mark.parametrize("amount", [0, -5])
def test_add_order_bad_amount(people, amount):
    with pytest.raises(ValueError):
        ex.add_order(people, 1, amount)


def test_add_order_unknown_user(people):
    before = count(people, "orders")
    with pytest.raises(ValueError):
        ex.add_order(people, 99, 5)
    assert count(people, "orders") == before


# ---------- update_email ----------


def test_update_email(people):
    assert ex.update_email(people, 1, "ana@new.io") is True
    assert ex.get_user(people, 1)["email"] == "ana@new.io"
    assert not people.in_transaction


def test_update_email_missing_user(people):
    assert ex.update_email(people, 99, "x@x.io") is False


def test_update_email_duplicate(people):
    with pytest.raises(ValueError):
        ex.update_email(people, 1, "ben@x.io")
    assert ex.get_user(people, 1)["email"] == "ana@x.io"


# ---------- total_spent_by_user ----------


def test_total_spent_by_user(people):
    assert ex.total_spent_by_user(people) == [
        ("Ben", 30.0),
        ("Ana", 19.5),
        ("Dan", 19.5),
        ("Cleo", 0.0),
    ]


def test_total_spent_by_user_rounding(conn):
    ex.add_user(conn, "Eve", "eve@x.io")
    conn.executemany(
        "INSERT INTO orders (user_id, amount) VALUES (1, ?)", [(0.1,), (0.2,)]
    )
    conn.commit()
    assert ex.total_spent_by_user(conn) == [("Eve", 0.3)]


def test_total_spent_by_user_empty(conn):
    assert ex.total_spent_by_user(conn) == []


# ---------- import_users ----------


def test_import_users(people):
    rows = [("Eve", "eve@x.io"), ("Fay", "fay@x.io")]
    assert ex.import_users(people, rows) == 2
    assert names(ex.find_users_by_name(people, "")) == [
        "Ana",
        "Ben",
        "Cleo",
        "Dan",
        "Eve",
        "Fay",
    ]


def test_import_users_all_or_nothing(people):
    rows = iter([("Eve", "eve@x.io"), ("Fay", "fay@x.io"), ("Copy", "ana@x.io")])
    with pytest.raises(ValueError):
        ex.import_users(people, rows)
    assert count(people, "users") == 4
    assert not people.in_transaction


def test_import_users_duplicates_within_batch(conn):
    with pytest.raises(ValueError):
        ex.import_users(conn, [("A", "same@x.io"), ("B", "same@x.io")])
    assert count(conn, "users") == 0


def test_import_users_empty(conn):
    assert ex.import_users(conn, []) == 0
