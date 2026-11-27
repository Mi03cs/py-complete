class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self._balance = balance

    def show_balance(self):
        return self._balance

account = BankAccount("Ali", 500)
print(account.show_balance())

"""
Case 1 - Easy:
One underscore before balance is a warning that it is internal.
Other programmers should use show_balance instead of touching _balance directly.
The method gives controlled read access to the value.
Python still allows direct access, so the underscore is a team convention.
"""

class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self.__balance = balance

    def get_balance(self):
        return self.__balance

    def set_balance(self, amount):
        if amount < 0:
            return "Balance cannot be negative"
        self.__balance = amount
        return "Balance updated"

account = BankAccount("Sara", 800)
print(account.get_balance())
print(account.set_balance(1000))
print(account.get_balance())

"""
Case 2 - Medium:
Two underscores make the attribute private through name mangling.
get_balance gives a safe way to read the value.
set_balance checks the new amount before changing anything.
Invalid data is rejected, so the object stays in a valid state.
"""

class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    @property
    def price(self):
        return self._price

    @price.setter
    def price(self, value):
        if value < 0:
            raise ValueError("Price cannot be negative")
        self._price = value

product = Product("Book", 20)
print(product.price)
product.price = 25
print(product.price)

"""
Case 3 - Advanced:
@property lets a method act like a normal attribute.
The getter returns the saved _price value.
The setter runs whenever we assign to product.price.
Negative prices are blocked before they can be stored.
"""

class Temperature:
    def __init__(self, celsius):
        self._celsius = celsius

    @property
    def celsius(self):
        return self._celsius

    @property
    def fahrenheit(self):
        return self._celsius * 9 / 5 + 32

    @celsius.setter
    def celsius(self, value):
        if value < -273.15:
            raise ValueError("Temperature is too low")
        self._celsius = value

temp = Temperature(25)
print(temp.fahrenheit)
temp.celsius = 30
print(temp.fahrenheit)

"""
Case 4 - Extra:
The class stores one private value in Celsius.
celsius is a property with a getter and a validating setter.
fahrenheit is a read-only property that converts on demand.
Changing celsius automatically changes what fahrenheit returns.
"""

class Account:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.__balance = balance
        self.history = []

    @property
    def balance(self):
        return self.__balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit must be positive")
        self.__balance += amount
        self.history.append(("deposit", amount))

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal must be positive")
        if amount > self.__balance:
            raise ValueError("Not enough money")
        self.__balance -= amount
        self.history.append(("withdraw", amount))

account = Account("Mia", 100)
account.deposit(50)
account.withdraw(30)
print("Balance:", account.balance)
print("History:", account.history)

"""
Case 5 - Industrial:
The balance is private and can only be read through a property.
All changes must go through deposit or withdraw.
Each method validates the amount and records the action in history.
This keeps the account safe and gives a clear audit trail.
"""
