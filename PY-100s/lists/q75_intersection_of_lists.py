list1 = [1, 2, 3, 4, 5]
list2 = [4, 5, 6, 7]
common = []
for item in list1:
    if item in list2:
        common.append(item)
print("Intersection:", common)

"""
I had two sample lists.
I looked at each item in the first list and checked if it was in the second.
I collected the common items and printed them.
"""
