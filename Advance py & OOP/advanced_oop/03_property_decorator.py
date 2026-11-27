class Circle:
    def __init__(self, radius):
        self.radius = radius

    @property
    def diameter(self):
        return self.radius * 2

circle = Circle(5)
print("Radius:", circle.radius)
print("Diameter:", circle.diameter)

"""
Case 1 - Easy:
@property turns a method into an attribute-like value.
We read circle.diameter without brackets, like a normal field.
The value is calculated from radius each time it is read.
This keeps stored data and calculated data clearly separate.
"""

class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    @property
    def price(self):
        return self._price

    @price.setter
    def price(self, value):
        if value < 0:
            raise ValueError("Price cannot be negative")
        self._price = value

product = Product("Book", 20)
product.price = 25
print(product.price)
try:
    product.price = -5
except ValueError as error:
    print("Rejected:", error)

"""
Case 2 - Medium:
The getter returns the private _price value.
The setter runs when we write product.price = 25.
A negative value raises an error instead of being stored.
Callers still use a simple attribute, but we keep control inside the class.
"""

class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    @property
    def area(self):
        return self.width * self.height

    @property
    def is_square(self):
        return self.width == self.height

rectangle = Rectangle(4, 4)
print("Area:", rectangle.area)
print("Is square?", rectangle.is_square)

"""
Case 3 - Advanced:
area and is_square are both calculated from the stored dimensions.
No separate fields are needed, so they cannot get out of sync.
If width or height changes, both properties update automatically.
This is useful for values that depend on other values.
"""

class User:
    def __init__(self, email):
        self.email = email

    @property
    def domain(self):
        return self.email.split("@")[-1]

    @property
    def masked_email(self):
        return self.email[0] + "***@" + self.domain

user = User("ali@example.com")
print("Domain:", user.domain)
print("Masked:", user.masked_email)
del user.email
try:
    print(user.domain)
except AttributeError as error:
    print("Email missing:", type(error).__name__)

"""
Case 4 - Extra:
domain pulls the part after the @ sign from the email.
masked_email builds a safe version for display.
Deleting email makes the property fail because its source is gone.
This shows that properties depend on the data behind them.
"""

from functools import cached_property

class Report:
    def __init__(self, rows):
        self.rows = rows
        self.reads = 0

    @cached_property
    def summary(self):
        self.reads += 1
        print("Building summary")
        return {"count": len(self.rows), "total": sum(self.rows)}

report = Report([10, 20, 30])
print(report.summary)
print(report.summary)
print("Times built:", report.reads)

"""
Case 5 - Industrial:
cached_property runs the calculation once and saves the answer.
The second read uses the saved value, so the print happens once.
reads stays at 1, which proves the work was not repeated.
This helps when a property is expensive to build.
"""
