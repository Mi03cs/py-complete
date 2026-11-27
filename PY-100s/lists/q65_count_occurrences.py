items = [1, 2, 3, 2, 4, 2, 5]
target = 2
count = 0
for item in items:
    if item == target:
        count += 1
print(target, "appears", count, "times")

"""
I made a list with some repeated values and chose 2 as the target.
I went through the list and added one to count whenever I saw the target.
Then I printed how many times it appeared.
"""
