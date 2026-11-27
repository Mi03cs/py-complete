import inspect
import logging
import traceback
import warnings

def parse_age(text):
    return int(text)

try:
    parse_age("abc")
except ValueError:
    print("Traceback follows:")
    print(traceback.format_exc())

"""
Case 1 - Easy:
format_exc() gives the full error text as a string.
It shows the call stack, which tells us where the problem started.
Printing it during development helps find the exact line.
In production, a logging system usually stores it instead.
"""

logging.basicConfig(level=logging.DEBUG, format="%(levelname)s: %(message)s", force=True)

def process_order(order_id):
    logging.debug("Starting order %s", order_id)
    total = order_id * 10
    logging.info("Order %s total is %s", order_id, total)
    return total

print("Result:", process_order(3))

"""
Case 2 - Medium:
Logging with placeholders avoids building strings too early.
DEBUG lines can be turned off later without editing the code.
INFO lines show normal progress.
This is more useful than print because levels can be filtered.
"""

def withdraw(balance, amount):
    assert amount > 0, "amount must be positive"
    assert amount <= balance, "not enough money"
    return balance - amount

print("Balance:", withdraw(500, 100))
try:
    withdraw(500, -10)
except AssertionError as error:
    print("Check failed:", error)

"""
Case 3 - Advanced:
assert checks a rule that should always be true.
The message after the comma explains what broke.
Assertions catch programmer mistakes early.
They are not for user input errors, because they can be disabled.
"""

def where_am_i():
    frame = inspect.currentframe()
    return inspect.getframeinfo(frame).lineno

line = where_am_i()
print("Helper defined near line:", line)
print("Call site line:", inspect.currentframe().f_lineno)

"""
Case 4 - Extra:
inspect can read information about the current code frame.
f_lineno is the line number currently running.
This can add location details to custom debug messages.
It is mainly a debugging tool, not normal application logic.
"""

def load_rate(value):
    if value < 0:
        warnings.warn("Negative rate is unusual", RuntimeWarning)
    try:
        return 100 / value
    except ZeroDivisionError as error:
        raise ValueError("Rate cannot be zero") from error

try:
    load_rate(-1)
    load_rate(0)
except ValueError as error:
    print("Public error:", error)
    print("Original cause:", type(error.__cause__).__name__)

"""
Case 5 - Industrial:
warnings.warn flags something suspicious without stopping the program.
The from keyword keeps the original error attached to the new one.
Callers see a clear ValueError but can still inspect the cause.
Good error context saves a lot of time during production debugging.
"""
