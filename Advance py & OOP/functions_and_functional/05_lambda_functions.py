square = lambda x: x * x
add = lambda a, b: a + b
print("Square of 7:", square(7))
print("Sum:", add(4, 6))

"""
Case 1 - Easy:
A lambda is a tiny function written on one line.
square takes one value and returns that value multiplied by itself.
add takes two values and returns their sum.
We call both lambdas just like normal functions.
"""

students = [("Ali", 82), ("Sara", 95), ("Mia", 88), ("John", 70)]
by_score = sorted(students, key=lambda item: item[1], reverse=True)
print("Ranking:", by_score)

"""
Case 2 - Medium:
We have student names paired with scores in tuples.
sorted() can take a key function that tells it what to compare.
The lambda picks item[1], which is the score.
reverse=True puts the highest score first.
"""

prices = [120, 45, 300, 80, 15]
with_tax = list(map(lambda p: round(p * 1.05, 2), prices))
cheap = list(filter(lambda p: p < 100, prices))
print("With tax:", with_tax)
print("Cheap items:", cheap)

"""
Case 3 - Advanced:
map() applies the lambda to every price and gives back a new collection.
filter() keeps only the prices that satisfy the lambda condition.
We wrap both results in list() so they are easy to print.
Small lambdas are useful when the logic is short and used only once.
"""

operations = {
    "add": lambda a, b: a + b,
    "sub": lambda a, b: a - b,
    "mul": lambda a, b: a * b
}
print(operations["add"](10, 5))
print(operations["mul"](10, 5))

"""
Case 4 - Extra:
Here lambdas are stored as values inside a dictionary.
Each key names an operation, and each value is a small function.
Looking up a key returns the lambda, and we call it with two numbers.
This is a simple dispatch table instead of a long if chain.
"""

users = [
    {"name": "Ali", "role": "admin", "active": True},
    {"name": "Sara", "role": "user", "active": False},
    {"name": "Mia", "role": "user", "active": True}
]
active_users = list(filter(lambda u: u["active"], users))
names = list(map(lambda u: u["name"].title(), active_users))
by_name = sorted(users, key=lambda u: u["name"].lower())
print("Active names:", names)
print("Sorted users:", by_name)

"""
Case 5 - Industrial:
This case cleans and sorts a list of user dictionaries.
filter() keeps only the active users.
map() turns each active user into a tidy display name.
sorted() uses a lambda key so names are compared in lowercase.
"""
