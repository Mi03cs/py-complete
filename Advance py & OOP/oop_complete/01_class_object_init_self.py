class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        return "My name is " + self.name + " and I am " + str(self.age)

student = Student("Ali", 22)
print(student.introduce())

"""
Case 1 - Easy:
class Student is the blueprint for making student objects.
__init__ runs automatically when we create a new object.
self points to the object being built, so self.name stores data on that object.
introduce() reads the stored values and returns a sentence.
"""

class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        return self.balance

    def withdraw(self, amount):
        if amount > self.balance:
            return "Not enough money"
        self.balance -= amount
        return self.balance

account = BankAccount("Sara", 500)
print(account.deposit(200))
print(account.withdraw(100))
print("Final balance:", account.balance)

"""
Case 2 - Medium:
Here the object keeps its own owner and balance.
deposit() changes the balance that belongs to this account.
withdraw() checks the balance before taking money out.
Each method returns the current balance so the caller can see the change.
"""

class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

cart = [Product("book", 20), Product("pen", 5), Product("bag", 35)]
total = 0
for item in cart:
    print(item.name, "costs", item.price)
    total += item.price
print("Cart total:", total)

"""
Case 3 - Advanced:
We create three Product objects and keep them in a list.
Each object stores its own name and price.
The loop reads those attributes and adds each price to a running total.
Objects make it easy to treat related data as one unit.
"""

class UserProfile:
    def __init__(self, username, email):
        if "@" not in email:
            raise ValueError("Email is not valid")
        self.username = username
        self.email = email

    def show(self):
        return self.username + " <" + self.email + ">"

profile = UserProfile("mia99", "mia@example.com")
print(profile.show())

try:
    bad = UserProfile("ali", "ali.example.com")
except ValueError as error:
    print("Could not create profile:", error)

"""
Case 4 - Extra:
This class checks its input before saving anything.
If the email has no @ sign, __init__ raises ValueError.
A valid profile is created normally and shown with show().
The bad profile is stopped early, so an invalid object never exists.
"""

from dataclasses import dataclass

@dataclass
class Order:
    order_id: int
    customer: str
    amount: float
    paid: bool = False

    def mark_paid(self):
        self.paid = True
        return self

order = Order(101, "Sara", 250.0)
print(order)
order.mark_paid()
print(order)

"""
Case 5 - Industrial:
@dataclass writes the common init, print, and comparison methods for us.
The class still stores normal fields such as order_id and amount.
mark_paid() changes the object and returns self for chaining.
This is a clean way to model simple business records in real projects.
"""
