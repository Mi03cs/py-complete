from abc import ABC, abstractmethod

class Payment(ABC):
    @abstractmethod
    def pay(self, amount):
        raise NotImplementedError("Subclasses must implement pay")

class CardPayment(Payment):
    def pay(self, amount):
        return "Card paid " + str(amount)

payment = CardPayment()
print(payment.pay(250))

"""
Case 1 - Easy:
ABC means this class is only a blueprint, not one we create directly.
@abstractmethod forces child classes to provide their own pay method.
The base method raises an error if a child forgets to override it.
CardPayment supplies the real behaviour.
"""

class Shape(ABC):
    @abstractmethod
    def area(self):
        raise NotImplementedError

class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return round(3.14159 * self.radius * self.radius, 2)

for shape in [Rectangle(4, 5), Circle(3)]:
    print(type(shape).__name__, shape.area())

"""
Case 2 - Medium:
Shape says every shape must have an area method.
Rectangle and Circle each write their own formula.
The loop treats both objects as Shape without knowing the exact type.
This lets us add new shapes without changing the loop.
"""

class Repository(ABC):
    @property
    @abstractmethod
    def table_name(self):
        raise NotImplementedError

    @abstractmethod
    def find(self, item_id):
        raise NotImplementedError

class UserRepository(Repository):
    table_name = "users"

    def find(self, item_id):
        return {"id": item_id, "name": "User " + str(item_id)}

repo = UserRepository()
print("Table:", repo.table_name)
print("Found:", repo.find(7))

"""
Case 3 - Advanced:
An abstract property forces children to provide required data.
Order matters, so @property goes above @abstractmethod.
UserRepository supplies both the table name and the find method.
This is common when interfaces need values as well as methods.
"""

class Report(ABC):
    def build(self):
        header = self.header()
        body = self.body()
        return header + "\n" + body

    @abstractmethod
    def header(self):
        raise NotImplementedError

    @abstractmethod
    def body(self):
        raise NotImplementedError

class SalesReport(Report):
    def header(self):
        return "SALES REPORT"

    def body(self):
        return "Total: 500"

print(Report.build.__name__)
print(SalesReport().build())

"""
Case 4 - Extra:
build is a concrete template method that defines the steps.
The child only fills in header and body.
Every report keeps the same structure, so output stays consistent.
This pattern is widely used in frameworks and pipelines.
"""

from abc import ABC, abstractmethod

class Exporter(ABC):
    registry = {}

    def __init_subclass__(cls, key=None, **kwargs):
        super().__init_subclass__(**kwargs)
        if key:
            cls.registry[key] = cls

    @abstractmethod
    def export(self, rows):
        raise NotImplementedError

class CsvExporter(Exporter, key="csv"):
    def export(self, rows):
        return "CSV: " + ",".join(rows)

class JsonExporter(Exporter, key="json"):
    def export(self, rows):
        return "JSON: " + str(rows)

exporter = Exporter.registry["json"]()
print(exporter.export(["a", "b"]))
print("Available keys:", list(Exporter.registry))

"""
Case 5 - Industrial:
__init_subclass__ runs automatically when a child class is defined.
Each child registers itself under a short key.
The app can pick an exporter by name without a long if chain.
Adding a new exporter only needs a new class.
"""
