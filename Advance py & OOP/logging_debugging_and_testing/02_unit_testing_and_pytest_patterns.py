import io
import unittest
from unittest.mock import patch

def add(a, b):
    return a + b

def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b

def normalize_email(text):
    return text.strip().lower()

def test_add():
    assert add(2, 3) == 5
    assert add(-1, 1) == 0

test_add()
print("Simple assertions passed")

"""
Case 1 - Easy:
A test is a normal function that checks a result with assert.
If the condition is false, assert raises an error and the test fails.
Here both calls to add return the expected answers.
This is the smallest possible test style.
"""

class MathTests(unittest.TestCase):
    def test_add(self):
        self.assertEqual(add(4, 5), 9)

    def test_divide(self):
        self.assertEqual(divide(10, 2), 5)

    def test_divide_error(self):
        with self.assertRaises(ValueError):
            divide(10, 0)

suite = unittest.TestLoader().loadTestsFromTestCase(MathTests)
stream = io.StringIO()
result = unittest.TextTestRunner(stream=stream, verbosity=1).run(suite)
print("Tests run:", result.testsRun)
print("All passed:", result.wasSuccessful())

"""
Case 2 - Medium:
unittest groups tests inside a TestCase class.
assertEqual checks values, and assertRaises checks failures.
A TestSuite runs all the test methods together.
The result object tells us how many ran and whether they passed.
"""

def test_normalize_email():
    assert normalize_email("  Ali@Example.COM ") == "ali@example.com"

def test_divide_fraction():
    assert divide(1, 4) == 0.25

tests = [test_normalize_email, test_divide_fraction]
for test in tests:
    test()
    print("Passed:", test.__name__)

"""
Case 3 - Advanced:
pytest-style tests are plain functions with assert statements.
No special base class is needed for these simple checks.
We call each test function in a small loop to keep this file runnable.
In a real project, pytest would discover and run them automatically.
"""

def make_user_fixture():
    return {"name": "Ali", "email": "  ALI@example.com "}

def test_user_fixture():
    user = make_user_fixture()
    user["email"] = normalize_email(user["email"])
    assert user["email"] == "ali@example.com"
    assert user["name"] == "Ali"

test_user_fixture()
print("Fixture test passed")

"""
Case 4 - Extra:
A fixture is a helper that builds data a test needs.
make_user_fixture returns a fresh user dictionary each time.
The test cleans the email and checks two things about the result.
Fixtures keep tests short and avoid repeated setup code.
"""

with patch("builtins.print") as fake_print:
    print("inside a test")
    fake_print.assert_called_once_with("inside a test")

with patch("__main__.divide", return_value=99) as fake_divide:
    result = fake_divide(10, 2)
    assert result == 99
    fake_divide.assert_called_once_with(10, 2)

print("Mock checks passed")

"""
Case 5 - Industrial:
patch replaces a function while a test is running.
The first patch records a print call instead of writing to the screen.
The second patch swaps divide for a fake that always returns 99.
Mocks help test code that talks to slow or external systems.
"""
