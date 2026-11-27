class A:
    def show(self):
        return "A"

class B(A):
    def show(self):
        return "B -> " + super().show()

class C(B):
    def show(self):
        return "C -> " + super().show()

print(C().show())

"""
Case 1 - Easy:
A is the grandparent, B is the parent, and C is the child.
Each class overrides show and calls the next method with super().
The call starts at C, then moves to B, then to A.
The final text shows the whole chain in order.
"""

class Person:
    def __init__(self, name):
        self.name = name

class Student(Person):
    def __init__(self, name, course):
        super().__init__(name)
        self.course = course

class GraduateStudent(Student):
    def __init__(self, name, course, thesis):
        super().__init__(name, course)
        self.thesis = thesis

grad = GraduateStudent("Ali", "Python", "Data pipelines")
print(grad.name, grad.course, grad.thesis)

"""
Case 2 - Medium:
GraduateStudent inherits from Student, which inherits from Person.
Each constructor passes the shared data one level up.
Person stores name, Student adds course, and GraduateStudent adds thesis.
One object ends up with all three pieces of data.
"""

class Vehicle:
    def describe(self):
        return "Vehicle"

class Car(Vehicle):
    def describe(self):
        return "Car -> " + super().describe()

class ElectricCar(Car):
    def describe(self):
        return "ElectricCar -> " + super().describe()

print(ElectricCar().describe())

"""
Case 3 - Advanced:
The chain has three levels, and every level adds a label.
ElectricCar calls Car, and Car calls Vehicle.
super() follows the parent link one step at a time.
The result reads from the most specific class back to the general one.
"""

class Account:
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance

    def info(self):
        return self.owner + " has " + str(self.balance)

class SavingsAccount(Account):
    def __init__(self, owner, balance, rate):
        super().__init__(owner, balance)
        self.rate = rate

    def info(self):
        return super().info() + " at " + str(self.rate * 100) + "%"

class PremiumSavings(SavingsAccount):
    def __init__(self, owner, balance, rate, bonus):
        super().__init__(owner, balance, rate)
        self.bonus = bonus

    def info(self):
        return super().info() + " with bonus " + str(self.bonus)

account = PremiumSavings("Sara", 5000, 0.06, 500)
print(account.info())

"""
Case 4 - Extra:
PremiumSavings extends SavingsAccount, which extends Account.
Each constructor uses super to set up the level above it.
Each info method adds one more detail to the text.
The final sentence contains owner, balance, rate, and bonus.
"""

class Account:
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance

    def monthly_fee(self):
        return 0

class SavingsAccount(Account):
    def monthly_fee(self):
        return 5

class PremiumSavings(SavingsAccount):
    def monthly_fee(self):
        return super().monthly_fee() + 10

    def total_after_fee(self):
        return self.balance - self.monthly_fee()

account = PremiumSavings("Ali", 1000)
print("Fee:", account.monthly_fee())
print("Balance after fee:", account.total_after_fee())

"""
Case 5 - Industrial:
The base account has no monthly fee.
SavingsAccount adds a five-unit fee.
PremiumSavings calls the parent fee and adds ten more.
total_after_fee uses the final fee without repeating the calculation.
"""
