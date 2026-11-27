import sqlite3
import tempfile
from pathlib import Path

connection = sqlite3.connect(":memory:")
connection.execute("CREATE TABLE students (id INTEGER PRIMARY KEY, name TEXT)")
connection.execute("INSERT INTO students (name) VALUES (?)", ("Ali",))
row = connection.execute("SELECT id, name FROM students").fetchone()
print("Student:", row)
connection.close()

"""
Case 1 - Easy:
An in-memory database lives only while the program runs.
CREATE TABLE sets the columns, and INSERT adds one row.
The question mark keeps values separate from the SQL text.
fetchone() returns the first matching row as a tuple.
"""

with tempfile.TemporaryDirectory() as tmp:
    db_path = Path(tmp) / "shop.db"
    connection = sqlite3.connect(db_path)
    with connection:
        connection.execute("CREATE TABLE products (name TEXT, price REAL)")
        connection.executemany(
            "INSERT INTO products (name, price) VALUES (?, ?)",
            [("Book", 20), ("Pen", 3), ("Bag", 45)]
        )
    rows = connection.execute(
        "SELECT name, price FROM products WHERE price < ? ORDER BY price",
        (30,)
    ).fetchall()
    print("Affordable:", rows)
    connection.close()

"""
Case 2 - Medium:
The with connection block commits when the work finishes cleanly.
executemany() inserts several rows without repeating the same statement.
The query uses a parameter so the price is not written into the SQL text.
The temporary folder removes the local database file at the end.
"""

connection = sqlite3.connect(":memory:")
connection.execute("CREATE TABLE customers (id INTEGER PRIMARY KEY, name TEXT)")
connection.execute("CREATE TABLE orders (id INTEGER PRIMARY KEY, customer_id INTEGER, amount REAL)")
with connection:
    connection.executemany(
        "INSERT INTO customers (id, name) VALUES (?, ?)",
        [(1, "Ali"), (2, "Sara")]
    )
    connection.executemany(
        "INSERT INTO orders (id, customer_id, amount) VALUES (?, ?, ?)",
        [(1, 1, 100), (2, 1, 50), (3, 2, 200)]
    )
query = (
    "SELECT c.name, COUNT(o.id), ROUND(SUM(o.amount), 2) "
    "FROM customers c JOIN orders o ON o.customer_id = c.id "
    "GROUP BY c.name ORDER BY SUM(o.amount) DESC"
)
for name, count, total in connection.execute(query):
    print(name, "orders:", count, "total:", total)
connection.close()

"""
Case 3 - Advanced:
JOIN links each order to its customer through customer_id.
GROUP BY collects rows that belong to the same customer.
COUNT and SUM work on each group, not on the whole table.
ORDER BY puts the biggest spender first.
"""

connection = sqlite3.connect(":memory:")
connection.execute("CREATE TABLE tasks (id INTEGER PRIMARY KEY, title TEXT, status TEXT)")
with connection:
    connection.executemany(
        "INSERT INTO tasks (title, status) VALUES (?, ?)",
        [("Write report", "open"), ("Pay bill", "open"), ("Send mail", "done")]
    )
connection.execute("CREATE INDEX idx_tasks_status ON tasks(status)")
indexes = connection.execute(
    "SELECT name FROM sqlite_master WHERE type = ?",
    ("index",)
).fetchall()
plan = connection.execute(
    "EXPLAIN QUERY PLAN SELECT title FROM tasks WHERE status = ?",
    ("open",)
).fetchall()
print("Indexes:", indexes)
print("Plan:", [item[3] for item in plan])
connection.close()

"""
Case 4 - Extra:
An index helps SQLite find rows faster for a common search.
sqlite_master is a built-in table that stores database details.
EXPLAIN QUERY PLAN shows how SQLite plans to run a query.
This helps spot slow searches before the app has much data.
"""

class OrderRepository:
    def __init__(self, connection):
        self.connection = connection
        self.connection.row_factory = sqlite3.Row

    def setup(self):
        with self.connection:
            self.connection.execute(
                "CREATE TABLE orders (sku TEXT, amount REAL)"
            )

    def add(self, sku, amount):
        with self.connection:
            cursor = self.connection.execute(
                "INSERT INTO orders (sku, amount) VALUES (?, ?)",
                (sku, amount)
            )
            return cursor.lastrowid

    def all(self):
        rows = self.connection.execute("SELECT * FROM orders").fetchall()
        return [dict(row) for row in rows]

    def total(self):
        return self.connection.execute(
            "SELECT ROUND(SUM(amount), 2) FROM orders"
        ).fetchone()[0]

connection = sqlite3.connect(":memory:")
repository = OrderRepository(connection)
repository.setup()
repository.add("BOOK-1", 20)
repository.add("PEN-2", 3)
print("Orders:", repository.all())
print("Total:", repository.total())
connection.close()

"""
Case 5 - Industrial:
A repository keeps SQL in one place instead of spreading it across the app.
row_factory makes each result behave like a dictionary.
Each write uses a with block so changes are committed safely.
Callers work with simple methods and do not need to write SQL.
"""
