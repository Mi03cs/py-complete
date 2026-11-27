python_group = {"Ali", "Sara", "John", "Mia"}
data_group = {"Sara", "Mia", "Zara", "Omar"}
print("Union:", python_group | data_group)
print("Intersection:", python_group & data_group)
print("Python only:", python_group - data_group)
print("Data only:", data_group - python_group)

"""
Case 1 - Easy:
We make two sets for two class groups.
The pipe symbol gives the union, which contains everyone from both groups.
The ampersand gives the intersection, which contains people in both groups.
The minus sign gives the items that are only in the first set.
"""

required = {"python", "sql", "git"}
candidate = {"python", "excel", "git", "communication"}
matched = required & candidate
missing = required - candidate
extra = candidate - required
print("Matched skills:", matched)
print("Missing skills:", missing)
print("Extra skills:", extra)
print("Ready for interview?", required <= candidate)

"""
Case 2 - Medium:
Here we compare the skills a job needs with the skills a candidate has.
Intersection shows the skills that match the job.
Difference shows what is missing and what extra skills the candidate brings.
The <= check asks whether all required skills are inside the candidate set.
"""

frontend = {"html", "css", "javascript"}
backend = {"python", "sql", "javascript"}
full_stack = frontend | backend
only_one = frontend ^ backend
print("Full stack:", full_stack)
print("Only in one side:", only_one)
print("Frontend subset of full stack?", frontend <= full_stack)
print("Any shared skills?", not frontend.isdisjoint(backend))

"""
Case 3 - Advanced:
We use two skill sets and combine them into a full-stack set.
The caret symbol gives the symmetric difference, so shared skills are removed.
The <= check proves that every frontend skill is inside the full-stack set.
isdisjoint() tells us whether the two sets have no common items at all.
"""

cart_a = {"apple", "milk", "bread"}
cart_b = {"milk", "eggs", "bread", "coffee"}
common = cart_a & cart_b
all_items = cart_a | cart_b
print("Items in both carts:", common)
print("All items to buy:", all_items)
print("Only in first cart:", cart_a - cart_b)

"""
Case 4 - Extra:
Two shopping carts are stored as sets of item names.
The intersection shows what both carts already have.
The union gives the full shopping list without repeating milk or bread.
The difference shows what only the first cart contains.
"""

role_permissions = {
    "viewer": {"read"},
    "editor": {"read", "write"},
    "admin": {"read", "write", "delete"}
}
user_roles = {"editor", "viewer"}
allowed = set()
for role in user_roles:
    allowed = allowed | role_permissions[role]
required = {"read", "write"}
print("Allowed actions:", allowed)
print("Missing actions:", required - allowed)
print("Can delete?", "delete" in allowed)

"""
Case 5 - Industrial:
In a real app, permissions are often grouped by role.
We start with an empty set and join the permissions of every role the user has.
The difference shows which required actions are still missing.
A membership check then answers a yes-or-no access question.
"""
