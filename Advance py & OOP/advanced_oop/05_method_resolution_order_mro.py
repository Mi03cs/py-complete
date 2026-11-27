class Parent:
    def who(self):
        return "Parent"

class Child(Parent):
    label = "Child"

obj = Child()
print("Result:", obj.who())
print("MRO:")
for cls in Child.__mro__:
    print(cls.__name__)

"""
Case 1 - Easy:
Python looks for a method on the child first, then the parent.
__mro__ shows that lookup order.
Child has no who method, so the Parent version is used.
object is always last because every class inherits from it.
"""

class A:
    def tag(self):
        return "A"

class B:
    def tag(self):
        return "B"

class C(A, B):
    def source(self):
        return "C uses " + super().tag()

print(C().source())
print("Order:", [cls.__name__ for cls in C.__mro__])

"""
Case 2 - Medium:
C lists A before B, so Python finds A.tag first.
super().tag() starts the search after C in the MRO.
The source method adds its own text to the parent result.
Changing the parent order would change which tag runs.
"""

class A:
    def message(self):
        return "A -> " + super().message()

class B:
    def message(self):
        return "B"

class C(A, B):
    def message(self):
        return "C -> " + super().message()

print(C().message())
print("MRO:", [cls.__name__ for cls in C.__mro__])

"""
Case 3 - Advanced:
A and C call super(), so the call moves along the MRO.
B stops the chain by returning text without calling super().
The final result shows C, then A, then B in order.
Stopping at the right place avoids an error from object having no message method.
"""

class JsonMixin:
    def to_json(self):
        return "JSON: " + str(self.data)

class LogMixin:
    def to_json(self):
        return "LOG + " + super().to_json()

class Record(LogMixin, JsonMixin):
    def __init__(self, data):
        self.data = data

record = Record({"id": 1})
print(record.to_json())
print("MRO:", [cls.__name__ for cls in Record.__mro__])

"""
Case 4 - Extra:
LogMixin wants to wrap the JSON output with a log prefix.
super().to_json() passes the call to the next class in the MRO.
JsonMixin sits after LogMixin, so it supplies the base text.
This is how mixins can add behaviour without duplicating methods.
"""

class Validator:
    def validate(self):
        if not self.name:
            raise ValueError("Name is required")
        return super().validate() if hasattr(super(), "validate") else "validated"

class Timestamped:
    def validate(self):
        return "timestamped + " + (super().validate() if hasattr(super(), "validate") else "checked")

class UserModel(Validator, Timestamped):
    def __init__(self, name):
        self.name = name

user = UserModel("Mia")
print("Validation:", user.validate())
print("MRO:", [cls.__name__ for cls in UserModel.__mro__])

"""
Case 5 - Industrial:
In real mixins, each class should hand work along with super().
hasattr checks whether the next class has the method before calling it.
Validator checks the data, and Timestamped adds its own step.
The MRO makes the final order clear and predictable.
"""
