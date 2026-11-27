class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return self.name + " makes a sound"

class Dog(Animal):
    def __init__(self, name, breed):
        super().__init__(name)
        self.breed = breed

dog = Dog("Bruno", "Labrador")
print(dog.speak())
print("Breed:", dog.breed)

"""
Case 1 - Easy:
Animal is the parent class and Dog is the child class.
Dog inherits the name setup and the speak method from Animal.
super().__init__(name) runs the parent constructor first.
Then Dog adds its own breed attribute.
"""

class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def details(self):
        return self.name + " earns " + str(self.salary)

class Manager(Employee):
    def __init__(self, name, salary, team_size):
        super().__init__(name, salary)
        self.team_size = team_size

    def details(self):
        return super().details() + " and leads " + str(self.team_size) + " people"

manager = Manager("Sara", 80000, 6)
print(manager.details())

"""
Case 2 - Medium:
Manager inherits the normal employee data and behaviour.
super().__init__ sets up name and salary without repeating code.
The child details method calls the parent details method first.
Then it adds the team size to the returned sentence.
"""

class Vehicle:
    def __init__(self, brand, wheels):
        self.brand = brand
        self.wheels = wheels

    def info(self):
        return self.brand + " has " + str(self.wheels) + " wheels"

class Car(Vehicle):
    def __init__(self, brand, doors):
        super().__init__(brand, 4)
        self.doors = doors

    def info(self):
        return super().info() + " and " + str(self.doors) + " doors"

car = Car("Toyota", 4)
print(car.info())

"""
Case 3 - Advanced:
Car passes a fixed wheel count to the Vehicle constructor.
The parent stores the brand and wheels, while the child stores doors.
Car.info calls the parent info method and extends its result.
This avoids copying the same brand and wheel text in both classes.
"""

class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance

    def add_interest(self, rate):
        self.balance += self.balance * rate

class SavingsAccount(BankAccount):
    def __init__(self, owner, balance, rate):
        super().__init__(owner, balance)
        self.rate = rate

    def add_interest(self):
        super().add_interest(self.rate)
        return self.balance

savings = SavingsAccount("Ali", 1000, 0.05)
print("Balance after interest:", savings.add_interest())

"""
Case 4 - Extra:
BankAccount has a general add_interest method that accepts a rate.
SavingsAccount stores its own rate and hides that detail from the caller.
The child method calls the parent method with the saved rate.
Then it returns the updated balance.
"""

class User:
    def __init__(self, name, email):
        self.name = name
        self.email = email
        self.permissions = {"read"}

    def can(self, action):
        return action in self.permissions

class AdminUser(User):
    def __init__(self, name, email):
        super().__init__(name, email)
        self.permissions = self.permissions | {"write", "delete"}

    def can(self, action):
        return super().can(action)

admin = AdminUser("Mia", "mia@example.com")
print("Admin can delete?", admin.can("delete"))
print("Permissions:", admin.permissions)

"""
Case 5 - Industrial:
User sets up a basic account with read permission.
AdminUser calls the parent constructor first, then adds more permissions.
The union keeps the existing read permission and adds write and delete.
can() still uses the parent check, so the permission logic stays in one place.
"""
