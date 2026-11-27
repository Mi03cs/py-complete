from dataclasses import dataclass
from typing import Optional

@dataclass
class User:
    id: Optional[int]
    name: str
    active: bool

row = {"id": 1, "name": "Ali", "active": True}
user = User(**row)
print("Object:", user)
print("As row:", vars(user))
print("Name:", user.name)

"""
Case 1 - Easy:
An ORM maps a table row to a normal Python object.
The dataclass stores the three columns as three attributes.
Passing a dictionary as keywords turns the row into a User.
vars(user) shows the same data back as a dictionary.
"""

@dataclass
class Task:
    id: Optional[int]
    title: str
    done: bool = False

class MemorySession:
    def __init__(self):
        self.items = {}
        self.next_id = 1

    def add(self, task):
        task.id = self.next_id
        self.next_id += 1
        self.items[task.id] = task

    def get(self, task_id):
        return self.items.get(task_id)

session = MemorySession()
task = Task(id=None, title="Write report")
session.add(task)
print("Saved id:", task.id)
print("Found:", session.get(1))

"""
Case 2 - Medium:
A session tracks objects we want to save.
add() gives the task an id and stores it in memory.
SQLAlchemy does this with SQL tables, but the idea is the same.
get() looks up an object by its primary key.
"""

@dataclass
class Product:
    id: Optional[int]
    name: str
    price: float
    category: str

class Query:
    def __init__(self, items):
        self.items = items

    def filter(self, **criteria):
        matched = [
            item for item in self.items
            if all(getattr(item, key) == value for key, value in criteria.items())
        ]
        return Query(matched)

    def all(self):
        return self.items

products = [
    Product(1, "Book", 20, "school"),
    Product(2, "Pen", 3, "school"),
    Product(3, "Bag", 45, "travel")
]
query = Query(products).filter(category="school")
print("School items:", [item.name for item in query.all()])
print("Cheap school item:", query.filter(price=3).all()[0].name)

"""
Case 3 - Advanced:
filter() builds a new query instead of changing the original one.
Keyword arguments name the attributes to compare.
Chaining filters narrows the results step by step.
This is the basic shape of query builders in ORMs.
"""

@dataclass
class User:
    id: int
    name: str

@dataclass
class Order:
    id: int
    user_id: int
    amount: float

class ShopStore:
    def __init__(self, users, orders):
        self.users = users
        self.orders = orders

    def orders_for(self, user):
        return [order for order in self.orders if order.user_id == user.id]

    def total_for(self, user):
        return sum(order.amount for order in self.orders_for(user))

ali = User(1, "Ali")
store = ShopStore([ali], [Order(1, 1, 50), Order(2, 1, 25)])
print("Orders:", len(store.orders_for(ali)))
print("Total:", store.total_for(ali))

"""
Case 4 - Extra:
Orders link back to users through user_id.
The store resolves that link with a normal list search.
orders_for() behaves like a relationship on the User object.
Real ORMs do the same job with foreign keys and lazy loading.
"""

@dataclass
class User:
    id: int
    name: str

class UnitOfWork:
    def __init__(self, rows):
        self.rows = rows
        self.identity_map = {}
        self.dirty = set()

    def get_user(self, user_id):
        if user_id not in self.identity_map:
            row = self.rows[user_id]
            self.identity_map[user_id] = User(row["id"], row["name"])
        return self.identity_map[user_id]

    def rename(self, user_id, name):
        self.get_user(user_id).name = name
        self.dirty.add(user_id)

    def commit(self):
        for user_id in self.dirty:
            self.rows[user_id]["name"] = self.identity_map[user_id].name
        self.dirty.clear()

rows = {1: {"id": 1, "name": "Ali"}}
unit = UnitOfWork(rows)
first = unit.get_user(1)
second = unit.get_user(1)
unit.rename(1, "Alicia")
unit.commit()
print("Same object?", first is second)
print("Stored name:", rows[1]["name"])
print("Dirty after commit:", unit.dirty)

"""
Case 5 - Industrial:
An identity map keeps one object for each database row.
Calling get_user twice returns the same object, not two copies.
Changes are collected as dirty and written during commit.
SQLAlchemy uses this idea to avoid duplicate objects and lost edits.
"""
