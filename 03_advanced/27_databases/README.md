# 27 Databases

## What it is

A **database** stores data so it can be searched, changed and shared
safely. A **relational database** keeps data in **tables** made of **rows**
and **columns**, and you talk to it in **SQL** (Structured Query Language).

**SQLite** is a small relational database that lives in a single file (or in
memory). Python includes it in the standard library as `sqlite3`, so you
need nothing else to start.

## Why it matters

Almost every application stores data in a database: users, orders,
messages. Compared with JSON or CSV files, a database can find rows quickly
with indexes, keep data consistent with rules and transactions, and handle
many readers at once.

## Tables, keys and relationships

```text
users                         orders
+----+------+---------------+ +----+---------+--------+
| id | name | email         | | id | user_id | amount |
+----+------+---------------+ +----+---------+--------+
|  1 | Ana  | ana@x.io      | |  1 |       1 |  12.50 |
|  2 | Ben  | ben@x.io      | |  2 |       1 |   7.00 |
+----+------+---------------+ +----+---------+--------+
```

- A **primary key** (`id`) identifies each row uniquely.
- A **foreign key** (`orders.user_id`) points to a row in another table.
- A **constraint** is a rule the database enforces, such as `NOT NULL`,
  `UNIQUE` or `CHECK (amount > 0)`.

## SQL in one page

```sql
CREATE TABLE users (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    email TEXT NOT NULL UNIQUE
);

INSERT INTO users (name, email) VALUES ('Ana', 'ana@x.io');

SELECT name, email FROM users WHERE name LIKE 'A%' ORDER BY name LIMIT 10;

UPDATE users SET email = 'ana@new.io' WHERE id = 1;

DELETE FROM users WHERE id = 1;

-- Combine tables with a JOIN, and summarise with GROUP BY:
SELECT users.name, SUM(orders.amount) AS total
FROM users
JOIN orders ON orders.user_id = users.id
GROUP BY users.id;
```

- `JOIN` keeps only rows that match in both tables. `LEFT JOIN` keeps every
  row of the left table, with `NULL` where nothing matches.
- `COUNT`, `SUM`, `AVG`, `MIN` and `MAX` are **aggregate functions**.
  `COALESCE(x, 0)` replaces `NULL` with 0.

## Using `sqlite3`

```python
import sqlite3

conn = sqlite3.connect("shop.db")        # or ":memory:" for a temporary database
conn.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY,
        name TEXT NOT NULL,
        email TEXT NOT NULL UNIQUE
    )
""")

with conn:                               # a transaction: commit or roll back
    cursor = conn.execute(
        "INSERT INTO users (name, email) VALUES (?, ?)", ("Ana", "ana@x.io")
    )
    print(cursor.lastrowid)              # the new row's id

row = conn.execute("SELECT id, name FROM users WHERE email = ?", ("ana@x.io",)).fetchone()
print(row)                               # (1, 'Ana'), or None if nothing matched

for user_id, name in conn.execute("SELECT id, name FROM users ORDER BY name"):
    print(user_id, name)

conn.close()
```

- `execute()` returns a **cursor**: an object that walks through the
  results.
- `fetchone()` returns one row (a tuple) or `None`. `fetchall()` returns a
  list. You can also loop over the cursor.
- `cursor.rowcount` tells how many rows an `UPDATE` or `DELETE` changed.

### Rows as dictionaries

Set `row_factory` to get rows that also work like dictionaries:

```python
conn.row_factory = sqlite3.Row
row = conn.execute("SELECT id, name FROM users").fetchone()
print(row["name"], dict(row))
```

## Parameterised queries and SQL injection

**Never** build SQL by putting user input into the string:

```python
name = "x' OR '1'='1"
conn.execute(f"SELECT * FROM users WHERE name = '{name}'")   # DANGEROUS
```

The input changes the meaning of the query and returns every user. This
attack is called **SQL injection**, and it is one of the most common
security holes.

Always use **placeholders** and pass values separately. The database then
treats the values as data, never as SQL:

```python
conn.execute("SELECT * FROM users WHERE name = ?", (name,))        # safe
conn.execute("SELECT * FROM users WHERE name = :name", {"name": name})  # safe, named
```

- The values must be a tuple (note the comma in `(name,)`) or a dict.
- Placeholders work for **values** only, not for table or column names.
- Other databases use other placeholder styles (PostgreSQL's psycopg uses
  `%s`), but the rule is the same.

`executemany` runs one statement for many rows:

```python
rows = [("Ben", "ben@x.io"), ("Cleo", "cleo@x.io")]
with conn:
    conn.executemany("INSERT INTO users (name, email) VALUES (?, ?)", rows)
```

## Transactions

A **transaction** groups several changes so they happen **all or nothing**.
Moving money between accounts must never apply only the withdrawal.

`with conn:` commits the transaction if the block succeeds and **rolls
back** (undoes) every change if an exception is raised:

```python
try:
    with conn:
        conn.execute("UPDATE accounts SET balance = balance - 50 WHERE id = 1")
        conn.execute("UPDATE accounts SET balance = balance + 50 WHERE id = 2")
except sqlite3.Error:
    print("Transfer cancelled; nothing changed")
```

Note: `with conn:` does **not** close the connection. Use
`contextlib.closing(sqlite3.connect(...))` or call `conn.close()`.

## Constraints and errors

When a constraint is broken, `sqlite3` raises `sqlite3.IntegrityError`
(for example, a duplicate `UNIQUE` email). Catch it and turn it into a clear
error for your users.

SQLite only enforces foreign keys after this command, once per connection:

```python
conn.execute("PRAGMA foreign_keys = ON")
```

## Indexes

An **index** makes searches on a column fast, like the index of a book:

```sql
CREATE INDEX idx_orders_user_id ON orders (user_id);
```

Primary keys and `UNIQUE` columns get an index automatically.

## ORMs and other databases

- An **ORM** (Object-Relational Mapper) such as **SQLAlchemy** or the Django
  ORM maps tables to Python classes, so you write less SQL. Knowing SQL
  still helps you use them well.
- **PostgreSQL** and **MySQL** are server databases for larger applications.
  Their Python drivers follow the same DB-API style as `sqlite3`.

## Common mistakes

- **Building SQL with f-strings or `+`.** Use placeholders. Always.
- **Forgetting to commit.** Without `conn.commit()` or `with conn:`, changes
  are lost when the connection closes.
- **Writing `(value)` instead of `(value,)`** for a single parameter.
- **Expecting foreign keys to work in SQLite** without
  `PRAGMA foreign_keys = ON`.
- **Fetching everything and filtering in Python.** Let the database filter,
  sort and aggregate.
- **Leaving connections open.** Close them when you are done.

## Best practices

- Use parameterised queries for every value.
- Group related changes in a transaction.
- Let constraints (`NOT NULL`, `UNIQUE`, `CHECK`, foreign keys) protect your
  data.
- Keep SQL in small, well-named functions; test them with `":memory:"`
  databases.
- Add indexes for columns you search or join on often.

## Exercises

Open [exercises.py](exercises.py). Each test gets a fresh in-memory
database. Check your work with:

```bash
pytest 03_advanced/27_databases
```

## Interview questions

1. **What is SQL injection, and how do you prevent it?**
   An attack where user input is interpreted as SQL because it was inserted
   into the query string. Prevent it with parameterised queries
   (placeholders), never string formatting.

2. **What is a transaction?**
   A group of statements that succeed or fail together. It is committed as
   a whole, or rolled back so none of its changes remain.

3. **What is the difference between `JOIN` and `LEFT JOIN`?**
   `JOIN` (inner join) returns only rows that match in both tables.
   `LEFT JOIN` returns every row from the left table, with `NULL`s where the
   right table has no match.

4. **What do primary keys and foreign keys do?**
   A primary key uniquely identifies each row. A foreign key references a
   primary key in another table and keeps the relationship valid.

5. **Why add an index, and what does it cost?**
   It makes lookups, joins and sorting on a column much faster. It uses
   extra space and makes inserts and updates slightly slower.

## Summary

- Relational databases store rows in tables; SQL creates, reads, updates and
  deletes them.
- `sqlite3` is built in: `connect`, `execute`, `fetchone`, `fetchall`.
- Always use placeholders (`?` or `:name`) to prevent SQL injection.
- `with conn:` wraps a transaction: commit on success, roll back on error.
- Use constraints, foreign keys and indexes; close connections.
