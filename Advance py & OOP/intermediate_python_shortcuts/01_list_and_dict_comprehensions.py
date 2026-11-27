numbers = [1, 2, 3, 4, 5]
squares = [n * n for n in numbers]
print("Squares:", squares)

"""
Case 1 - Easy:
A list comprehension builds a new list in one line.
The part before for is the value we want to add.
The for part walks through each number in the old list.
The result is a normal list of squares.
"""

scores = [45, 82, 67, 91, 30, 76]
passed = [score for score in scores if score >= 60]
print("Passed scores:", passed)

"""
Case 2 - Medium:
Here we add an if condition to the comprehension.
Only scores of 60 or more are kept.
The condition is checked for every item in the list.
This is shorter than writing a loop and an append by hand.
"""

students = [("Ali", 82), ("Sara", 95), ("Mia", 88)]
score_map = {name: score for name, score in students}
print("Score map:", score_map)
print("Sara score:", score_map["Sara"])

"""
Case 3 - Advanced:
A dictionary comprehension uses curly braces and a key-value pair.
The for part unpacks each name and score from the tuple list.
Each name becomes a key and each score becomes its value.
The result is a dictionary we can look up by name.
"""

products = [
    {"name": "book", "price": 20},
    {"name": "pen", "price": 5},
    {"name": "bag", "price": 35}
]
names = [item["name"].title() for item in products]
expensive = {item["name"]: item["price"] for item in products if item["price"] > 10}
print("Names:", names)
print("Expensive:", expensive)

"""
Case 4 - Extra:
We use two comprehensions on the same list of product dictionaries.
The first one collects tidy display names.
The second one builds a dictionary of products above ten.
Each comprehension has a clear, single job.
"""

orders = [
    {"id": 1, "amount": 120, "status": "paid"},
    {"id": 2, "amount": 80, "status": "cancelled"},
    {"id": 3, "amount": 200, "status": "paid"}
]
paid_total = sum(order["amount"] for order in orders if order["status"] == "paid")
paid_ids = {order["id"]: order["amount"] for order in orders if order["status"] == "paid"}
print("Paid total:", paid_total)
print("Paid ids:", paid_ids)

"""
Case 5 - Industrial:
This report needs a total and a lookup table from the same orders.
The generator expression inside sum() adds only paid amounts.
The dictionary comprehension maps paid order ids to their amounts.
Both results come from simple filters without changing the source data.
"""
