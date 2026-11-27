def double(n):
    return n * 2

numbers = [1, 2, 3, 4]
doubled = list(map(double, numbers))
print("Doubled:", doubled)

"""
Case 1 - Easy:
A higher-order function can receive another function as an argument.
map() takes double and applies it to every number in the list.
The result is a map object, so list() turns it into a normal list.
Functions can be passed around just like numbers or strings.
"""

def is_adult(age):
    return age >= 18

ages = [12, 18, 25, 15, 30]
adults = list(filter(is_adult, ages))
print("Adult ages:", adults)

"""
Case 2 - Medium:
filter() keeps only the items for which the function returns True.
is_adult checks whether an age is 18 or more.
Only 18, 25, and 30 meet the rule.
The original ages list is not changed.
"""

names = ["Ali", "Sara", "Mia"]
scores = [82, 95, 88]
pairs = list(zip(names, scores))
print("Pairs:", pairs)
for name, score in zip(names, scores):
    print(name, "scored", score)

"""
Case 3 - Advanced:
zip() walks two lists at the same time and pairs their items.
list(zip(...)) shows all the pairs together.
A for loop can unpack each pair into name and score.
If one list is shorter, zip stops at the shorter length.
"""

prices = [100, 250, 80, 400, 60]
with_tax = map(lambda p: round(p * 1.05, 2), prices)
affordable = filter(lambda p: p <= 300, with_tax)
result = list(affordable)
print("Affordable prices with tax:", result)

"""
Case 4 - Extra:
Here map() and filter() are connected into a small pipeline.
map() adds tax to every price first.
filter() then keeps only prices that are 300 or less.
list() runs the pipeline and stores the final values.
"""

from functools import reduce
orders = [
    {"id": 1, "amount": 120, "status": "paid"},
    {"id": 2, "amount": 80, "status": "cancelled"},
    {"id": 3, "amount": 200, "status": "paid"}
]
paid = filter(lambda o: o["status"] == "paid", orders)
amounts = map(lambda o: o["amount"], paid)
total = reduce(lambda a, b: a + b, amounts, 0)
print("Total paid amount:", total)

"""
Case 5 - Industrial:
This pipeline works like a small report builder.
filter() removes cancelled orders, and map() keeps only the amounts.
reduce() folds the amounts into one running total, starting at zero.
The original order list stays unchanged.
"""
