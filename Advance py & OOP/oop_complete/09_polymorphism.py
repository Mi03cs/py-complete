class Dog:
    def speak(self):
        return "Woof"

class Cat:
    def speak(self):
        return "Meow"

for animal in [Dog(), Cat()]:
    print(animal.speak())

"""
Case 1 - Easy:
Both classes have a method named speak.
The loop calls the same method on each object.
Python chooses the method based on the object type.
This is polymorphism: one action, different behaviour.
"""

class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

class Circle:
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return round(3.14159 * self.radius ** 2, 2)

for shape in [Rectangle(4, 5), Circle(3)]:
    print(type(shape).__name__, shape.area())

"""
Case 2 - Medium:
Rectangle and Circle are not related by inheritance here.
They still share the same area method name.
The loop treats both objects the same way.
Each object supplies its own area formula.
"""

class CsvExporter:
    def export(self, data):
        return "CSV: " + ",".join(data)

class JsonExporter:
    def export(self, data):
        return '{"items": "' + ",".join(data) + '"}'

def run_export(exporter, data):
    return exporter.export(data)

print(run_export(CsvExporter(), ["a", "b"]))
print(run_export(JsonExporter(), ["a", "b"]))

"""
Case 3 - Advanced:
This is duck typing: if an object has export, we can use it.
run_export does not check the class name.
It simply calls the method and trusts the object to know what to do.
The same function works with two different exporter classes.
"""

from abc import ABC, abstractmethod

class Notification(ABC):
    @abstractmethod
    def send(self, message):
        raise NotImplementedError("Subclasses must implement send")

class Email(Notification):
    def send(self, message):
        return "Email: " + message

class Sms(Notification):
    def send(self, message):
        return "SMS: " + message

for channel in [Email(), Sms()]:
    print(channel.send("Your code is 1234"))

"""
Case 4 - Extra:
ABC marks Notification as an abstract base class.
@abstractmethod says every child must provide its own send method.
Email and Sms both implement send in their own way.
The loop uses the shared send name on each child object.
"""

class PaymentMethod:
    def pay(self, amount):
        raise NotImplementedError

class CardPayment(PaymentMethod):
    def pay(self, amount):
        return "Card paid " + str(amount)

class UpiPayment(PaymentMethod):
    def pay(self, amount):
        return "UPI paid " + str(amount)

class Checkout:
    def __init__(self, method):
        self.method = method

    def finish(self, amount):
        return self.method.pay(amount)

for method in [CardPayment(), UpiPayment()]:
    checkout = Checkout(method)
    print(checkout.finish(199))

"""
Case 5 - Industrial:
Checkout is written once and works with any payment method.
The method object is passed into the constructor.
finish calls pay without knowing which payment class it holds.
New payment types can be added without changing Checkout.
"""
