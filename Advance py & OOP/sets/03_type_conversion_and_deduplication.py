numbers = [1, 2, 2, 3, 4, 4, 5]
unique_numbers = list(set(numbers))
print("Original:", numbers)
print("As a set:", set(numbers))
print("Back to list:", unique_numbers)

"""
Case 1 - Easy:
We begin with a list that has repeated numbers.
Calling set() converts the list and drops the repeats.
Calling list() converts the set back into a list.
The order can change because sets are not ordered.
"""

names = ["Ali", "Sara", "Ali", "Mia", "Sara", "John"]
unique_names = []
seen = set()
for name in names:
    if name not in seen:
        seen.add(name)
        unique_names.append(name)
print("Unique names in original order:", unique_names)

"""
Case 2 - Medium:
Here we want unique names but we also want to keep the first-seen order.
The set remembers which names we have already met.
The list stores the names in the order they first appeared.
We only add a name when it is not in the set.
"""

tags = ("python", "data", "python", "ai", "data")
tag_set = set(tags)
sorted_tags = sorted(tag_set)
frozen_tags = frozenset(tag_set)
print("Set:", tag_set)
print("Sorted list:", sorted_tags)
print("Frozen set:", frozen_tags)
print("Can we add to frozen set?", hasattr(frozen_tags, "add"))

"""
Case 3 - Advanced:
We start with a tuple of tags that contains duplicates.
set(tags) removes the repeats, and sorted() turns the set into an ordered list.
frozenset() makes a set that cannot be changed after it is created.
hasattr() checks for an add method, and a frozen set does not have one.
"""

records = [
    {"id": 1, "email": "ali@example.com"},
    {"id": 2, "email": "sara@example.com"},
    {"id": 3, "email": "ali@example.com"},
    {"id": 4, "email": "mia@example.com"}
]
seen_emails = set()
clean_records = []
for record in records:
    email = record["email"].strip().lower()
    if email not in seen_emails:
        seen_emails.add(email)
        clean_records.append(record)
print("Clean records:", clean_records)
print("Unique emails:", len(seen_emails))

"""
Case 4 - Industrial:
This case cleans a list of user records before saving them.
We normalise each email with strip() and lower() so small differences do not matter.
The set blocks an email we have already accepted.
The list keeps the records in their original order.
"""
