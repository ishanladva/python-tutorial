"""Examples for topic 27: Databases.

Run this file with: python examples.py

Everything happens in an in-memory database, so no file is created.
"""

import sqlite3
from contextlib import closing

with closing(sqlite3.connect(":memory:")) as conn:
    conn.execute("PRAGMA foreign_keys = ON")

    # ---------- Creating tables ----------

    conn.executescript(
        """
        CREATE TABLE users (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE
        );
        CREATE TABLE orders (
            id INTEGER PRIMARY KEY,
            user_id INTEGER NOT NULL REFERENCES users (id),
            amount REAL NOT NULL CHECK (amount > 0)
        );
        CREATE INDEX idx_orders_user_id ON orders (user_id);
        """
    )

    # ---------- Inserting with placeholders ----------

    with conn:
        cursor = conn.execute(
            "INSERT INTO users (name, email) VALUES (?, ?)", ("Ana", "ana@x.io")
        )
        print("New user id:", cursor.lastrowid)
        conn.executemany(
            "INSERT INTO users (name, email) VALUES (:name, :email)",
            [
                {"name": "Ben", "email": "ben@x.io"},
                {"name": "Cleo", "email": "cleo@x.io"},
            ],
        )
        conn.executemany(
            "INSERT INTO orders (user_id, amount) VALUES (?, ?)",
            [(1, 12.5), (1, 7.0), (2, 30.0)],
        )

    # ---------- Reading ----------

    print(
        "One row:",
        conn.execute("SELECT id, name FROM users WHERE id = ?", (2,)).fetchone(),
    )
    print(
        "No row:", conn.execute("SELECT id FROM users WHERE id = ?", (99,)).fetchone()
    )
    print("All rows:", conn.execute("SELECT name FROM users ORDER BY name").fetchall())

    conn.row_factory = sqlite3.Row
    row = conn.execute("SELECT * FROM users WHERE email = ?", ("ana@x.io",)).fetchone()
    print("Row as dict:", dict(row), "| name:", row["name"])
    conn.row_factory = None

    # ---------- JOIN, LEFT JOIN and GROUP BY ----------

    query = """
        SELECT users.name, COUNT(orders.id), COALESCE(SUM(orders.amount), 0)
        FROM users
        LEFT JOIN orders ON orders.user_id = users.id
        GROUP BY users.id
        ORDER BY users.name
    """
    for name, count, total in conn.execute(query):
        print(f"{name}: {count} orders, total {total:.2f}")

    # ---------- UPDATE and rowcount ----------

    with conn:
        cursor = conn.execute(
            "UPDATE users SET email = ? WHERE name = ?", ("ana@new.io", "Ana")
        )
    print("Rows updated:", cursor.rowcount)

    # ---------- SQL injection ----------

    evil = "x' OR '1'='1"
    unsafe_sql = f"SELECT name FROM users WHERE name = '{evil}'"  # never do this!
    print("Unsafe query returns:", conn.execute(unsafe_sql).fetchall())
    safe = conn.execute("SELECT name FROM users WHERE name = ?", (evil,)).fetchall()
    print("Safe query returns:", safe)

    # ---------- Constraints ----------

    for sql, values in [
        ("INSERT INTO users (name, email) VALUES (?, ?)", ("Dup", "ben@x.io")),
        ("INSERT INTO orders (user_id, amount) VALUES (?, ?)", (99, 5.0)),
        ("INSERT INTO orders (user_id, amount) VALUES (?, ?)", (1, -5.0)),
    ]:
        try:
            with conn:
                conn.execute(sql, values)
        except sqlite3.IntegrityError as error:
            print("IntegrityError:", error)

    # ---------- Transactions: all or nothing ----------

    conn.execute("CREATE TABLE accounts (id INTEGER PRIMARY KEY, balance REAL)")
    with conn:
        conn.executemany("INSERT INTO accounts VALUES (?, ?)", [(1, 100.0), (2, 0.0)])

    def transfer(amount: float) -> None:
        with conn:
            conn.execute(
                "UPDATE accounts SET balance = balance + ? WHERE id = 2", (amount,)
            )
            balance = conn.execute(
                "SELECT balance FROM accounts WHERE id = 1"
            ).fetchone()[0]
            if balance < amount:
                raise ValueError("not enough money")
            conn.execute(
                "UPDATE accounts SET balance = balance - ? WHERE id = 1", (amount,)
            )

    transfer(30)
    try:
        transfer(500)
    except ValueError as error:
        print("Transfer failed:", error)
    print("Balances:", conn.execute("SELECT id, balance FROM accounts").fetchall())
