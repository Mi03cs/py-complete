import csv
import json
import tempfile
from pathlib import Path

with tempfile.TemporaryDirectory() as tmp:
    path = Path(tmp) / "user.json"
    user = {"name": "Ali", "age": 22, "active": True}
    path.write_text(json.dumps(user, indent=2), encoding="utf-8")
    loaded = json.loads(path.read_text(encoding="utf-8"))
    print(loaded)
    print("Name:", loaded["name"])

"""
Case 1 - Easy:
json.dumps() turns a Python dictionary into JSON text.
indent=2 makes the saved file easy for humans to read.
We write that text to a temporary file and read it back.
json.loads() turns the JSON text into a normal dictionary again.
"""

with tempfile.TemporaryDirectory() as tmp:
    path = Path(tmp) / "tasks.json"
    tasks = [{"id": 1, "title": "Write report", "done": False}]
    path.write_text(json.dumps(tasks, indent=2), encoding="utf-8")
    tasks = json.loads(path.read_text(encoding="utf-8"))
    tasks.append({"id": 2, "title": "Send email", "done": True})
    tasks[0]["done"] = True
    path.write_text(json.dumps(tasks, indent=2), encoding="utf-8")
    print(path.read_text(encoding="utf-8"))

"""
Case 2 - Medium:
We start with a JSON list that holds one task.
After loading the file, we get a normal Python list of dictionaries.
We add a second task and change the first task to done.
Saving the list again writes both updates to the same file.
"""

with tempfile.TemporaryDirectory() as tmp:
    path = Path(tmp) / "students.csv"
    students = [
        {"name": "Ali", "score": 82},
        {"name": "Sara", "score": 95},
        {"name": "Mia", "score": 88}
    ]
    with open(path, "w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=["name", "score"])
        writer.writeheader()
        writer.writerows(students)
    with open(path, "r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)
        for row in reader:
            print(row["name"], row["score"])

"""
Case 3 - Advanced:
DictWriter writes a list of dictionaries as CSV rows.
fieldnames tells it which keys to use and in what order.
writeheader() writes the first row with column names.
DictReader reads each data row back as a dictionary.
"""

with tempfile.TemporaryDirectory() as tmp:
    path = Path(tmp) / "expenses.csv"
    header = ["item", "amount"]
    with open(path, "w", encoding="utf-8", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(header)
        writer.writerow(["book", 20])
    with open(path, "a", encoding="utf-8", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["pen", 5])
        writer.writerow(["bag", 35])
    with open(path, "r", encoding="utf-8", newline="") as file:
        rows = list(csv.DictReader(file))
    total = 0
    for row in rows:
        total += int(row["amount"])
    print("Expense rows:", rows)
    print("Total:", total)

"""
Case 4 - Extra:
The first block creates a CSV file with a header and one row.
The second block opens the same file in append mode and adds two rows.
newline is set to an empty string so CSV writing works correctly on all systems.
DictReader gives us dictionaries, and we add the amount values into a total.
"""

with tempfile.TemporaryDirectory() as tmp:
    base = Path(tmp)
    report = [
        {"product": "book", "units": 2, "price": 20},
        {"product": "pen", "units": 10, "price": 5},
        {"product": "bag", "units": 1, "price": 35}
    ]
    json_path = base / "report.json"
    csv_path = base / "report.csv"
    json_path.write_text(json.dumps(report, indent=2), encoding="utf-8")
    with open(csv_path, "w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=["product", "units", "price", "total"])
        writer.writeheader()
        for item in report:
            row = dict(item)
            row["total"] = item["units"] * item["price"]
            writer.writerow(row)
    print("JSON size:", json_path.stat().st_size)
    print("CSV content:")
    print(csv_path.read_text(encoding="utf-8"))

"""
Case 5 - Industrial:
This case exports the same report in two formats.
JSON keeps the full nested structure for other programs to read.
CSV adds a calculated total column so the file is useful in a spreadsheet.
Both files are written inside a temporary folder and then inspected.
"""
