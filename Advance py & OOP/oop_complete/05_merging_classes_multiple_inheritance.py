class Walker:
    def walk(self):
        return "Walking"

class Swimmer:
    def swim(self):
        return "Swimming"

class Duck(Walker, Swimmer):
    def describe(self):
        return "Duck can walk and swim"

duck = Duck()
print(duck.walk())
print(duck.swim())
print(duck.describe())

"""
Case 1 - Easy:
Duck inherits from both Walker and Swimmer.
Python allows a class to have more than one parent.
Duck gets walk from the first parent and swim from the second.
This is multiple inheritance.
"""

class A:
    def who(self):
        return "A"

class B:
    def who(self):
        return "B"

class C(A, B):
    label = "C object"

obj = C()
print("Result:", obj.who())
print("Label:", obj.label)
print("Lookup order:")
for cls in C.__mro__:
    print(cls.__name__)

"""
Case 2 - Medium:
Both A and B define a method with the same name.
C lists A before B, so Python looks in A first.
The result is A because that is the first match.
__mro__ shows the full method lookup order.
"""

class Logger:
    def handle(self):
        return "log"

class Validator:
    def handle(self):
        return "validate"

class Service(Logger, Validator):
    def handle(self):
        return "service -> " + super().handle()

service = Service()
print(service.handle())
print("MRO:")
for cls in Service.__mro__:
    print(cls.__name__)

"""
Case 3 - Advanced:
Service overrides handle and calls super().handle().
In multiple inheritance, super follows the method resolution order.
After Service, the next class is Logger, so its handle runs.
Logger does not call super, so the chain stops there.
"""

class TimestampMixin:
    def stamp(self):
        return "created at 10:00"

class JsonMixin:
    def to_json(self):
        return '{"name": "' + self.name + '"}'

class User(TimestampMixin, JsonMixin):
    def __init__(self, name):
        self.name = name

user = User("Ali")
print(user.stamp())
print(user.to_json())

"""
Case 4 - Extra:
A mixin is a small class that adds one reusable ability.
TimestampMixin adds stamp, and JsonMixin adds to_json.
User inherits both mixins and also keeps its own name data.
This keeps each ability separate and easy to reuse.
"""

class ValidationMixin:
    def validate(self):
        if not self.name:
            raise ValueError("Name is required")
        return True

class AuditMixin:
    def audit(self):
        return "audit: " + self.name + " saved"

class Model(ValidationMixin, AuditMixin):
    def __init__(self, name):
        self.name = name

    def save(self):
        self.validate()
        return self.audit()

model = Model("Sara")
print(model.save())

"""
Case 5 - Industrial:
ValidationMixin holds the reusable input check.
AuditMixin holds the reusable audit message.
Model combines both abilities with its own save workflow.
save() validates first and then records the audit line.
"""
