class Engine:
    def start(self):
        return "Engine started"

class Car:
    def __init__(self):
        self.engine = Engine()

    def start(self):
        return "Car: " + self.engine.start()

car = Car()
print(car.start())

"""
Case 1 - Easy:
Car has an Engine instead of inheriting from Engine.
The engine object is created inside the Car constructor.
Car.start asks its engine to start and adds its own label.
This is composition: one object is built from another object.
"""

class Book:
    def __init__(self, title):
        self.title = title

class Library:
    def __init__(self):
        self.books = []

    def add(self, book):
        self.books.append(book)

    def titles(self):
        result = []
        for book in self.books:
            result.append(book.title)
        return result

library = Library()
library.add(Book("Python Basics"))
library.add(Book("Clean Code"))
print(library.titles())

"""
Case 2 - Medium:
Library owns a list of Book objects.
add() stores a book inside that list.
titles() walks the list and collects only the titles.
Library does not need to inherit from Book to use books.
"""

class EmailSender:
    def send(self, message):
        return "Email sent: " + message

class Notifier:
    def __init__(self, sender):
        self.sender = sender

    def notify(self, message):
        return self.sender.send(message)

notifier = Notifier(EmailSender())
print(notifier.notify("Order shipped"))

"""
Case 3 - Advanced:
Notifier receives a sender object from outside.
It does not care whether the sender uses email, SMS, or another service.
notify() simply calls the send method on the object it was given.
This makes the notifier easy to test and easy to change.
"""

class PaymentGateway:
    def charge(self, amount):
        return "Charged " + str(amount)

class EmailService:
    def send_receipt(self, email):
        return "Receipt sent to " + email

class OrderService:
    def __init__(self, gateway, email_service):
        self.gateway = gateway
        self.email_service = email_service

    def checkout(self, amount, email):
        payment = self.gateway.charge(amount)
        receipt = self.email_service.send_receipt(email)
        return payment + " and " + receipt

service = OrderService(PaymentGateway(), EmailService())
print(service.checkout(250, "ali@example.com"))

"""
Case 4 - Extra:
OrderService is built from two separate helper objects.
The payment gateway handles money, and the email service handles receipts.
checkout calls each helper and combines their results.
This keeps each class focused on one job.
"""

class UserRepository:
    def __init__(self):
        self.users = {}

    def save(self, user):
        self.users[user["id"]] = user
        return user

class UserValidator:
    def validate(self, user):
        if not user.get("email"):
            raise ValueError("Email is required")
        return True

class UserService:
    def __init__(self, repo, validator):
        self.repo = repo
        self.validator = validator

    def register(self, user):
        self.validator.validate(user)
        return self.repo.save(user)

service = UserService(UserRepository(), UserValidator())
print(service.register({"id": 1, "name": "Mia", "email": "mia@example.com"}))

"""
Case 5 - Industrial:
UserService does not save or validate by itself.
It receives a repository and a validator through its constructor.
register validates first and then asks the repository to save.
In real projects this makes the service easy to swap and test.
"""
