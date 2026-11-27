def safe_divide(a, b):
    try:
        result = a / b
    except ZeroDivisionError:
        print("Cannot divide by zero")
        return None
    return result

print(safe_divide(10, 2))
print(safe_divide(10, 0))

"""
Case 1 - Easy:
The try block holds the code that might fail.
Dividing by zero raises ZeroDivisionError.
The except block catches that specific error and returns None.
The program keeps running instead of stopping with a traceback.
"""

def parse_age(text):
    try:
        age = int(text)
    except ValueError:
        print("That was not a whole number")
    else:
        print("Age accepted:", age)
    finally:
        print("Age check finished")

parse_age("22")
parse_age("abc")

"""
Case 2 - Medium:
int(text) can fail when the text is not a number.
except ValueError handles that bad input.
else runs only when no error happened.
finally always runs, so cleanup or status messages are not skipped.
"""

def load_settings(path):
    try:
        with open(path, "r", encoding="utf-8") as file:
            return file.read()
    except FileNotFoundError:
        print("Settings file not found")
    except PermissionError:
        print("No permission to read settings")
    return None

print(load_settings("missing_settings.txt"))

"""
Case 3 - Advanced:
We try to open a settings file and read it.
If the file is missing, Python raises FileNotFoundError.
A different except block handles PermissionError.
Each error gets a clear message, and the function returns None.
"""

def validate_order(items):
    if not items:
        raise ValueError("Order cannot be empty")
    for item in items:
        if item["qty"] <= 0:
            raise ValueError("Quantity must be positive")
    return "Order is valid"

try:
    print(validate_order([{"name": "book", "qty": 2}]))
    print(validate_order([]))
except ValueError as error:
    print("Order failed:", error)

"""
Case 4 - Extra:
The function checks the order and raises ValueError for bad data.
raise stops the normal flow and sends the error to the caller.
The try block calls the function twice.
The except block catches the empty-order error and prints its message.
"""

def process_records(records):
    results = []
    errors = []
    for record in records:
        try:
            amount = int(record["amount"])
            if amount < 0:
                raise ValueError("Negative amount")
            results.append(amount)
        except (KeyError, ValueError) as error:
            errors.append((record, str(error)))
        finally:
            print("Checked record:", record.get("id", "unknown"))
    return results, errors

records = [
    {"id": 1, "amount": "120"},
    {"id": 2, "amount": "abc"},
    {"id": 3},
    {"id": 4, "amount": "-5"}
]
good, bad = process_records(records)
print("Good amounts:", good)
print("Errors:", bad)

"""
Case 5 - Industrial:
Real import jobs must keep going even when one record is bad.
Each record is handled inside its own try block.
Good values go to results, and bad records go to errors with a reason.
finally prints progress, and the caller receives both lists.
"""
