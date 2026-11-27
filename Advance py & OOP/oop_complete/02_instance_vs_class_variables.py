class Student:
    school = "Green Valley School"

    def __init__(self, name):
        self.name = name

ali = Student("Ali")
sara = Student("Sara")
print(ali.name, "studies at", ali.school)
print(sara.name, "studies at", sara.school)

"""
Case 1 - Easy:
school is written directly inside the class, so it is a class variable.
name is set inside __init__ with self, so it is an instance variable.
Both objects share the same school value.
Each object still has its own separate name.
"""

class Visitor:
    total_visitors = 0

    def __init__(self, name):
        self.name = name
        Visitor.total_visitors += 1

first = Visitor("Ali")
second = Visitor("Sara")
print("Visitors:", Visitor.total_visitors)
print("First count:", first.total_visitors)

"""
Case 2 - Medium:
The class variable total_visitors keeps one shared count.
Every new object increases that count inside __init__.
We use Visitor.total_visitors to make it clear we mean the class value.
Instance objects can read the shared value, but the class owns it.
"""

class Team:
    members = []

    def __init__(self, name):
        self.name = name
        self.members = []

    def add(self, member):
        self.members.append(member)

red = Team("Red")
blue = Team("Blue")
red.add("Ali")
blue.add("Sara")
print("Red:", red.members)
print("Blue:", blue.members)
print("Class list:", Team.members)

"""
Case 3 - Advanced:
The class-level members list is a trap because lists are mutable.
Inside __init__ we create a fresh self.members list for each team.
Adding Ali to red does not affect blue.
The class list stays empty, which proves the objects do not share it.
"""

class Employee:
    company = "TechSoft"
    raise_percent = 5

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    @classmethod
    def change_raise(cls, percent):
        cls.raise_percent = percent

    def give_raise(self):
        self.salary += self.salary * Employee.raise_percent / 100

ali = Employee("Ali", 1000)
Employee.change_raise(10)
ali.give_raise()
print("Company:", ali.company)
print("New salary:", ali.salary)

"""
Case 4 - Extra:
company and raise_percent are shared class settings.
@classmethod receives the class as cls, so it can change class-level data.
change_raise(10) updates the percentage for all employees.
give_raise() then uses the new shared percentage for Ali.
"""

class ApiConfig:
    base_url = "https://api.example.com"
    timeout = 10
    retries = 3

    def __init__(self, service, **overrides):
        self.service = service
        self.base_url = overrides.get("base_url", ApiConfig.base_url)
        self.timeout = overrides.get("timeout", ApiConfig.timeout)
        self.retries = overrides.get("retries", ApiConfig.retries)

    def describe(self):
        return self.service + " -> " + self.base_url + " timeout=" + str(self.timeout)

users_api = ApiConfig("users")
slow_api = ApiConfig("reports", timeout=30, retries=5)
print(users_api.describe())
print(slow_api.describe())
print("Default timeout still:", ApiConfig.timeout)

"""
Case 5 - Industrial:
The class holds safe default settings for API clients.
__init__ copies those defaults onto each object and applies overrides.
Changing the reports client does not change the users client.
The class defaults stay the same, so new objects still start safely.
"""
