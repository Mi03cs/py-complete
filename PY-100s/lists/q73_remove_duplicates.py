items = [1, 2, 2, 3, 4, 4, 5, 1]
unique = []
for item in items:
    if item not in unique:
        unique.append(item)
print("List without duplicates:", unique)

"""
I made a list with repeated numbers.
I created an empty list and added a value only if it was not already there.
Then I printed the list with duplicates removed.
"""
