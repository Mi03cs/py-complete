from dataclasses import asdict, astuple, dataclass, field, fields, replace

@dataclass
class Student:
    name: str
    age: int

student = Student("Ali", 22)
print(student)
print("Name:", student.name)
print("Age:", student.age)

"""
Case 1 - Easy:
We add @dataclass above the class and Python writes the init method for us.
The fields name and age become normal attributes on the object.
print(student) shows a friendly representation with both values.
This removes boilerplate when a class mostly stores data.
"""

@dataclass
class Task:
    title: str
    done: bool = False
    tags: list = field(default_factory=list)

first = Task("Write report")
first.tags.append("work")
second = Task("Buy milk")
print(first)
print(second)
print("Same tag list?", first.tags is second.tags)

"""
Case 2 - Medium:
done has a simple default of False, so it can be skipped.
tags uses default_factory because a shared empty list would be dangerous.
Each task gets its own fresh list when it is created.
The final check prints False, which proves the lists are separate.
"""

@dataclass
class Product:
    name: str
    price: float
    qty: int = 1

product = Product("Book", 20.0, 2)
print("As dict:", asdict(product))
print("As tuple:", astuple(product))
renamed = replace(product, name="Notebook")
print("Renamed:", renamed)
print("Fields:", [item.name for item in fields(product)])

"""
Case 3 - Advanced:
asdict() converts the object into a normal dictionary.
astuple() converts it into a tuple of field values.
replace() copies the object and changes only the fields we name.
fields() lists the field definitions, which helps with generic code.
"""

@dataclass
class Payment:
    amount: float
    currency: str = "USD"

    def __post_init__(self):
        if self.amount <= 0:
            raise ValueError("Amount must be positive")
        self.currency = self.currency.upper()

ok = Payment(250, "usd")
print(ok)
try:
    Payment(-10)
except ValueError as error:
    print("Payment rejected:", error)

"""
Case 4 - Extra:
__post_init__ runs just after the generated constructor finishes.
We use it to check the amount and tidy the currency text.
A negative payment is rejected before the object can be used.
This keeps every Payment object valid from the moment it exists.
"""

@dataclass(frozen=True, slots=True, order=True)
class Money:
    amount: float
    currency: str = "USD"
    reference: str = field(default="", compare=False)

first = Money(100, "INR", "pay-1")
second = Money(200, "INR", "pay-2")
print("Sorted:", sorted([second, first]))
print("Reference ignored in compare?", first == Money(100, "INR", "other"))
try:
    first.amount = 500
except Exception as error:
    print("Frozen object error:", type(error).__name__)

"""
Case 5 - Industrial:
frozen=True stops changes after creation, which is good for value objects.
slots=True saves memory when many objects are created.
order=True lets Python sort Money objects by amount and currency.
compare=False keeps the reference out of equality checks.
"""
