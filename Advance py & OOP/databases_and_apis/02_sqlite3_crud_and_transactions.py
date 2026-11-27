import sqlite3

connection = sqlite3.connect(":memory:")
connection.execute("CREATE TABLE users (id INTEGER PRIMARY KEY, name TEXT, city TEXT)")
with connection:
    connection.execute("INSERT INTO users (name, city) VALUES (?, ?)", ("Ali", "Delhi"))
connection.execute("UPDATE users SET city = ? WHERE name = ?", ("Mumbai", "Ali"))
connection.execute("DELETE FROM users WHERE name = ?", ("Sara",))
print("Rows:", connection.execute("SELECT COUNT(*) FROM users").fetchone()[0])
connection.close()

"""
Case 1 - Easy:
CRUD means create, read, update, and delete rows.
with connection commits the insert when the block ends.
UPDATE changes a row, and DELETE removes rows that match.
The final count shows one user is still stored.
"""

connection = sqlite3.connect(":memory:")
connection.execute("CREATE TABLE accounts (name TEXT, balance REAL)")
try:
    with connection:
        connection.execute("INSERT INTO accounts VALUES (?, ?)", ("Ali", 100))
        connection.execute("INSERT INTO accounts VALUES (?, ?)", ("Sara", 200))
        raise ValueError("cancel this work")
except ValueError as error:
    print("Cancelled:", error)
print("Rows:", connection.execute("SELECT COUNT(*) FROM accounts").fetchone()[0])
connection.close()

"""
Case 2 - Medium:
A with connection block rolls back if an exception leaves the block.
Both inserts happen inside the same transaction.
The ValueError stops the block, so neither row is saved.
This is useful when several changes must succeed together.
"""

connection = sqlite3.connect(":memory:")
connection.execute("CREATE TABLE inventory (sku TEXT, qty INTEGER)")
connection.execute("INSERT INTO inventory VALUES (?, ?)", ("PEN", 10))
connection.execute("SAVEPOINT stock_change")
connection.execute("UPDATE inventory SET qty = qty - ? WHERE sku = ?", (4, "PEN"))
connection.execute("ROLLBACK TO stock_change")
connection.execute("RELEASE stock_change")
print("Quantity:", connection.execute("SELECT qty FROM inventory WHERE sku = ?", ("PEN",)).fetchone()[0])
connection.execute("UPDATE inventory SET qty = qty + ? WHERE sku = ?", (2, "PEN"))
print("After add:", connection.execute("SELECT qty FROM inventory WHERE sku = ?", ("PEN",)).fetchone()[0])
connection.close()

"""
Case 3 - Advanced:
A savepoint is a smaller transaction inside a larger one.
ROLLBACK TO undoes changes made after the savepoint.
RELEASE closes the savepoint so later work can continue.
This pattern helps when one step may need to be undone.
"""

connection = sqlite3.connect(":memory:")
connection.execute("CREATE TABLE prices (sku TEXT PRIMARY KEY, amount REAL)")
connection.executemany(
    "INSERT INTO prices (sku, amount) VALUES (?, ?) "
    "ON CONFLICT(sku) DO UPDATE SET amount = excluded.amount",
    [("BOOK", 10), ("PEN", 3), ("BOOK", 12)]
)
rows = connection.execute("SELECT sku, amount FROM prices ORDER BY sku").fetchall()
print("Prices:", rows)
connection.close()

"""
Case 4 - Extra:
ON CONFLICT handles a repeated primary key in a clean way.
Skipping an insert and updating the old row is often called upsert.
Here BOOK starts at 10 and ends at 12 after the second row.
This avoids extra SELECT statements before each write.
"""

class AccountService:
    def __init__(self, connection):
        self.connection = connection

    def setup(self):
        with self.connection:
            self.connection.execute("CREATE TABLE accounts (name TEXT, balance REAL)")

    def add(self, name, balance):
        with self.connection:
            self.connection.execute(
                "INSERT INTO accounts VALUES (?, ?)",
                (name, balance)
            )

    def transfer(self, source, target, amount):
        with self.connection:
            source_balance = self.connection.execute(
                "SELECT balance FROM accounts WHERE name = ?",
                (source,)
            ).fetchone()[0]
            if source_balance < amount:
                raise ValueError("Not enough money")
            self.connection.execute(
                "UPDATE accounts SET balance = balance - ? WHERE name = ?",
                (amount, source)
            )
            self.connection.execute(
                "UPDATE accounts SET balance = balance + ? WHERE name = ?",
                (amount, target)
            )

    def balances(self):
        return self.connection.execute(
            "SELECT name, balance FROM accounts ORDER BY name"
        ).fetchall()

connection = sqlite3.connect(":memory:")
service = AccountService(connection)
service.setup()
service.add("Ali", 500)
service.add("Sara", 100)
service.transfer("Ali", "Sara", 150)
try:
    service.transfer("Sara", "Ali", 900)
except ValueError as error:
    print("Rejected:", error)
print("Balances:", service.balances())
connection.close()

"""
Case 5 - Industrial:
The transfer method keeps both updates inside one transaction.
If the balance is too low, the error rolls back the whole transfer.
Money cannot leave one account without reaching the other account.
Putting money rules in the service keeps the database consistent.
"""
