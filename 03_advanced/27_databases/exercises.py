"""Exercises for topic 27: Databases.

Replace each "pass" with your answer, then run:
    pytest 03_advanced/27_databases

Every function receives an open sqlite3 connection. ALWAYS use
placeholders (?) for values. Commit your changes (use "with conn:").
"""

import sqlite3
from collections.abc import Iterable
from typing import Any

# ---------- Easy ----------


def create_schema(conn: sqlite3.Connection) -> None:
    """Create the tables (if they do not exist) and switch on foreign keys.

    Run "PRAGMA foreign_keys = ON", then create:
        users:  id INTEGER PRIMARY KEY, name TEXT NOT NULL,
                email TEXT NOT NULL UNIQUE
        orders: id INTEGER PRIMARY KEY,
                user_id INTEGER NOT NULL REFERENCES users (id),
                amount REAL NOT NULL CHECK (amount > 0)
    Calling it twice must not fail.
    """
    # Write your code here.
    pass


def add_user(conn: sqlite3.Connection, name: str, email: str) -> int:
    """Insert a user and return the new id.

    Raise ValueError if the email is already used (catch
    sqlite3.IntegrityError).

    Sample: add_user(conn, "Ana", "ana@x.io") -> 1
    """
    # Write your code here.
    pass


def get_user(conn: sqlite3.Connection, user_id: int) -> dict[str, Any] | None:
    """Return a user as {"id": ..., "name": ..., "email": ...}, or None.

    Sample: get_user(conn, 1) -> {"id": 1, "name": "Ana", "email": "ana@x.io"}
    """
    # Write your code here.
    pass


# ---------- Medium ----------


def find_users_by_name(conn: sqlite3.Connection, text: str) -> list[dict[str, Any]]:
    """Find users whose name contains text (ignoring case for A-Z).

    Use LIKE with a placeholder. The text is literal: "%" and "_" in it are
    not wildcards (hint: escape them and add ESCAPE '\\' to the query).
    Return the users as dicts (like get_user), sorted by name, then id.

    Sample: find_users_by_name(conn, "an") -> [Ana, Dan] (as dicts)
    """
    # Write your code here.
    pass


def add_order(conn: sqlite3.Connection, user_id: int, amount: float) -> int:
    """Insert an order for a user and return the new order id.

    Raise ValueError if amount is 0 or less, or if the user does not exist.

    Sample: add_order(conn, 1, 12.5) -> 1
    """
    # Write your code here.
    pass


def update_email(conn: sqlite3.Connection, user_id: int, email: str) -> bool:
    """Change a user's email. Return True if a user was updated.

    Return False if there is no such user. Raise ValueError if the email
    is already used by someone else.

    Sample: update_email(conn, 1, "ana@new.io") -> True
    """
    # Write your code here.
    pass


# ---------- Hard ----------


def total_spent_by_user(conn: sqlite3.Connection) -> list[tuple[str, float]]:
    """Return (name, total amount of their orders) for EVERY user.

    Users without orders have a total of 0.0. Round totals to 2 decimals.
    Sort by total (largest first), then by name. Do the work in one SQL
    query (LEFT JOIN, GROUP BY, COALESCE).

    Sample: [("Ben", 30.0), ("Ana", 19.5), ("Cleo", 0.0)]
    """
    # Write your code here.
    pass


def import_users(conn: sqlite3.Connection, rows: Iterable[tuple[str, str]]) -> int:
    """Insert many (name, email) users in ONE transaction: all or nothing.

    Use executemany. If any row breaks a constraint (for example, a
    duplicate email), insert nothing at all and raise ValueError.
    Return the number of users inserted.

    Sample: import_users(conn, [("Ben", "b@x.io"), ("Cleo", "c@x.io")]) -> 2
    """
    # Write your code here.
    pass
