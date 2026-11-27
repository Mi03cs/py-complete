import sqlite3
import tempfile
from contextlib import contextmanager
from pathlib import Path

class Timer:
    def __enter__(self):
        print("Start")
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        print("End")
        return False

with Timer():
    print("Working")

"""
Case 1 - Easy:
__enter__ runs when the with block starts.
__exit__ runs when the block ends, even if something fails.
The returned self becomes the value after as, if we use one.
Returning False lets an error continue normally.
"""

class TempNote:
    def __init__(self, path, text):
        self.path = Path(path)
        self.text = text

    def __enter__(self):
        self.path.write_text(self.text, encoding="utf-8")
        return self.path

    def __exit__(self, exc_type, exc_value, traceback):
        self.path.unlink()
        return False

with tempfile.TemporaryDirectory() as tmp:
    with TempNote(Path(tmp) / "note.txt", "hello") as path:
        print("Inside:", path.read_text(encoding="utf-8"))
    print("Exists after block?", path.exists())

"""
Case 2 - Medium:
__enter__ creates the file and returns its path.
__exit__ deletes the file when the block finishes.
The temporary folder is another context manager, so nesting is safe.
Cleanup happens even if code inside the block has a problem.
"""

@contextmanager
def section(name):
    print("Begin", name)
    try:
        yield name
    finally:
        print("Finish", name)

with section("report") as value:
    print("Inside", value)

"""
Case 3 - Advanced:
@contextmanager turns a generator function into a with-block helper.
Code before yield acts like __enter__.
Code after yield acts like __exit__.
The finally part still runs if the block raises an error.
"""

@contextmanager
def ignore_value_error():
    try:
        yield
    except ValueError as error:
        print("Ignored:", error)
        return True

with ignore_value_error():
    print("Before error")
    raise ValueError("bad input")

print("Still running")

"""
Case 4 - Extra:
Returning True from a context manager suppresses the error.
Here a ValueError is caught and printed instead of stopping the program.
The code after the with block still runs.
This should be used carefully, only for errors we truly understand.
"""

class Transaction:
    def __init__(self, connection):
        self.connection = connection

    def __enter__(self):
        return self.connection.cursor()

    def __exit__(self, exc_type, exc_value, traceback):
        if exc_type is None:
            self.connection.commit()
        else:
            self.connection.rollback()
        return False

connection = sqlite3.connect(":memory:")
connection.execute("CREATE TABLE orders (id INTEGER, amount REAL)")
with Transaction(connection) as cursor:
    cursor.execute("INSERT INTO orders VALUES (?, ?)", (1, 250))
print("Rows:", connection.execute("SELECT COUNT(*) FROM orders").fetchone()[0])
with connection:
    connection.execute("INSERT INTO orders VALUES (?, ?)", (2, 100))
print("Rows after second:", connection.execute("SELECT COUNT(*) FROM orders").fetchone()[0])

"""
Case 5 - Industrial:
The Transaction class commits only when the block finishes cleanly.
If an error happens, __exit__ rolls back the changes.
The with connection pattern does a similar commit or rollback job.
This keeps database work safe in real applications.
"""
