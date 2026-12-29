"""Solutions for topic 27: Databases.

Try the exercises yourself before you read these.
"""

import sqlite3
from collections.abc import Iterable
from typing import Any

SCHEMA = """
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    email TEXT NOT NULL UNIQUE
);
CREATE TABLE IF NOT EXISTS orders (
    id INTEGER PRIMARY KEY,
    user_id INTEGER NOT NULL REFERENCES users (id),
    amount REAL NOT NULL CHECK (amount > 0)
);
"""

# ---------- Easy ----------


def create_schema(conn: sqlite3.Connection) -> None:
    """Create the tables and switch on foreign keys."""
    conn.execute("PRAGMA foreign_keys = ON")
    conn.executescript(SCHEMA)  # runs several statements and commits


def add_user(conn: sqlite3.Connection, name: str, email: str) -> int:
    """Insert a user and return the new id."""
    try:
        with conn:
            cursor = conn.execute(
                "INSERT INTO users (name, email) VALUES (?, ?)", (name, email)
            )
    except sqlite3.IntegrityError:
        raise ValueError(f"email already used: {email}") from None
    assert cursor.lastrowid is not None
    return cursor.lastrowid


def row_to_user(row: tuple[Any, ...]) -> dict[str, Any]:
    """Turn an (id, name, email) row into a dict."""
    user_id, name, email = row
    return {"id": user_id, "name": name, "email": email}


def get_user(conn: sqlite3.Connection, user_id: int) -> dict[str, Any] | None:
    """Return a user as a dict, or None."""
    row = conn.execute(
        "SELECT id, name, email FROM users WHERE id = ?", (user_id,)
    ).fetchone()
    return row_to_user(row) if row else None


# ---------- Medium ----------


def find_users_by_name(conn: sqlite3.Connection, text: str) -> list[dict[str, Any]]:
    """Find users whose name contains text."""
    # Escape the escape character first, then the two wildcards.
    escaped = text.replace("\\", "\\\\").replace("%", "\\%").replace("_", "\\_")
    rows = conn.execute(
        "SELECT id, name, email FROM users "
        "WHERE name LIKE ? ESCAPE '\\' ORDER BY name, id",
        (f"%{escaped}%",),
    )
    return [row_to_user(row) for row in rows]


def add_order(conn: sqlite3.Connection, user_id: int, amount: float) -> int:
    """Insert an order and return its id."""
    if amount <= 0:
        raise ValueError("amount must be positive")
    try:
        with conn:
            cursor = conn.execute(
                "INSERT INTO orders (user_id, amount) VALUES (?, ?)", (user_id, amount)
            )
    except sqlite3.IntegrityError:
        # With foreign keys on, an unknown user_id breaks the constraint.
        raise ValueError(f"no user with id {user_id}") from None
    assert cursor.lastrowid is not None
    return cursor.lastrowid


def update_email(conn: sqlite3.Connection, user_id: int, email: str) -> bool:
    """Change a user's email. Return True if a user was updated."""
    try:
        with conn:
            cursor = conn.execute(
                "UPDATE users SET email = ? WHERE id = ?", (email, user_id)
            )
    except sqlite3.IntegrityError:
        raise ValueError(f"email already used: {email}") from None
    return cursor.rowcount == 1


# ---------- Hard ----------


def total_spent_by_user(conn: sqlite3.Connection) -> list[tuple[str, float]]:
    """Return (name, total) for every user, largest total first."""
    rows = conn.execute(
        """
        SELECT users.name, ROUND(COALESCE(SUM(orders.amount), 0), 2) AS total
        FROM users
        LEFT JOIN orders ON orders.user_id = users.id
        GROUP BY users.id
        ORDER BY total DESC, users.name
        """
    )
    return [(name, float(total)) for name, total in rows]


def import_users(conn: sqlite3.Connection, rows: Iterable[tuple[str, str]]) -> int:
    """Insert many users in one transaction: all or nothing."""
    rows = list(rows)
    try:
        # If executemany fails half-way, "with conn" rolls everything back.
        with conn:
            conn.executemany("INSERT INTO users (name, email) VALUES (?, ?)", rows)
    except sqlite3.IntegrityError as error:
        raise ValueError(f"import failed, nothing was saved: {error}") from None
    return len(rows)
