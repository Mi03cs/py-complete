class Animal:
    def speak(self):
        return "Some sound"

class Cat(Animal):
    def speak(self):
        return "Meow"

pet = Cat()
print(pet.speak())

"""
Case 1 - Easy:
Animal has a general speak method.
Cat defines its own speak method with the same name.
When we call speak on a Cat object, Python uses the child version.
This is called method overriding.
"""

class Report:
    def generate(self):
        return "Base report"

class SalesReport(Report):
    def generate(self):
        base = super().generate()
        return base + " with sales numbers"

report = SalesReport()
print(report.generate())

"""
Case 2 - Medium:
SalesReport overrides generate, but it still wants the parent work.
super().generate() runs the original Report method.
The child takes that result and adds more text.
This is useful when the child only needs to extend one small part.
"""

class Shape:
    def area(self):
        return 0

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

shapes = [Rectangle(4, 5), Circle(3)]
for shape in shapes:
    print(shape.__class__.__name__, "area:", shape.area())

"""
Case 3 - Advanced:
Shape gives every shape a common area method.
Rectangle and Circle each override area with their own formula.
The loop calls the same method name on different objects.
Each object answers with the correct area for its own shape.
"""

class Notification:
    def send(self, message):
        return "Sending: " + message

class EmailNotification(Notification):
    def send(self, message):
        return "Email -> " + message

class SmsNotification(Notification):
    def send(self, message):
        return "SMS -> " + message

for notifier in [EmailNotification(), SmsNotification()]:
    print(notifier.send("Your order is ready"))

"""
Case 4 - Extra:
The parent class defines a general send method.
Two child classes override send with their own delivery style.
The caller can use both objects in the same loop.
The object type decides which send method runs.
"""

class PaymentProcessor:
    def pay(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be positive")
        return self.complete(amount)

    def complete(self, amount):
        raise NotImplementedError

class CardProcessor(PaymentProcessor):
    def complete(self, amount):
        return "Card charged " + str(amount)

class WalletProcessor(PaymentProcessor):
    def complete(self, amount):
        return "Wallet debited " + str(amount)

processors = [CardProcessor(), WalletProcessor()]
for processor in processors:
    print(processor.pay(250))

"""
Case 5 - Industrial:
The base processor keeps the shared validation in pay().
complete() is left for each payment type to override.
CardProcessor and WalletProcessor provide their own completion steps.
The public method stays the same while the inner step changes.
"""
