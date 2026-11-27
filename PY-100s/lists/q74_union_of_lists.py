list1 = [1, 2, 3, 4]
list2 = [3, 4, 5, 6]
union = list1.copy()
for item in list2:
    if item not in union:
        union.append(item)
print("Union:", union)

"""
I copied the first list into a new list.
I checked each item of the second list and added it only if it was missing.
The final list had all items from both lists without repeats.
"""
