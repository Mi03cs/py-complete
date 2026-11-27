from datetime import datetime

class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    @classmethod
    def from_text(cls, text):
        name, age = text.split(",")
        return cls(name, int(age))

student = Student.from_text("Ali,22")
print(student.name, student.age)

"""
Case 1 - Easy:
@classmethod makes the method receive the class as its first argument.
from_text builds an object from one comma-separated string.
cls(name, age) creates a Student, so we do not hard-code the class name.
This is called an alternative constructor.
"""

class Order:
    created = 0

    def __init__(self, order_id):
        self.order_id = order_id
        Order.created += 1

    @classmethod
    def total_created(cls):
        return cls.created

first = Order(1)
second = Order(2)
print("Orders made:", Order.total_created())
print("From object:", second.total_created())

"""
Case 2 - Medium:
created lives on the class, so every order shares the same counter.
The classmethod reads cls.created rather than a value on one object.
It can be called on the class or on a single order object.
This is useful for shared counts and settings.
"""

class Temperature:
    def __init__(self, celsius):
        self.celsius = celsius

    @staticmethod
    def to_fahrenheit(celsius):
        return celsius * 9 / 5 + 32

    def report(self):
        return str(self.celsius) + "C is " + str(self.to_fahrenheit(self.celsius)) + "F"

print(Temperature.to_fahrenheit(25))
print(Temperature(25).report())

"""
Case 3 - Advanced:
A staticmethod does not receive self or cls.
It is just a helper function stored inside the class.
to_fahrenheit uses only its argument, so it does not need object data.
Keeping it in the class makes it easy to find and reuse.
"""

class User:
    def __init__(self, name):
        self.name = name

    @classmethod
    def guest(cls, name="guest"):
        return cls(name)

    def kind(self):
        return "regular"

class Admin(User):
    def kind(self):
        return "admin"

print(type(User.guest()).__name__)
print(type(Admin.guest()).__name__)
print(Admin.guest("Mia").kind())

"""
Case 4 - Extra:
Because guest uses cls, it creates whatever class calls it.
User.guest() makes a User, and Admin.guest() makes an Admin.
The child class keeps its own kind method.
This helps factory methods work correctly with subclasses.
"""

class Connector:
    registry = {}

    def __init__(self, name):
        self.name = name

    @classmethod
    def register(cls, kind, maker):
        cls.registry[kind] = maker

    @classmethod
    def create(cls, kind):
        return cls.registry[kind]()

    @staticmethod
    def label(name):
        return name.strip().upper()

Connector.register("sql", lambda: Connector("SQL Connector"))
Connector.register("api", lambda: Connector("API Connector"))
print(Connector.create("sql").name)
print(Connector.label("  api connector  "))

"""
Case 5 - Industrial:
A registry maps a string name to a function that builds a connector.
register() is a classmethod because the registry is shared.
create() looks up the name and calls the matching maker.
static helper methods keep small formatting jobs beside the class.
"""
