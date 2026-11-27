items = [4, 7, 4, 2, 9, 4, 1]
target = 4
result = []
for item in items:
    if item != target:
        result.append(item)
print("List after removal:", result)

"""
I started with a list that had the number 4 in several places.
I built a new list and only added items that were not 4.
Then I printed the cleaned list.
"""
