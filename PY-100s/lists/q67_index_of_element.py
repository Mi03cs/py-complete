names = ["Ali", "Sara", "John", "Mia", "Sara"]
target = "Sara"
position = -1
for i in range(len(names)):
    if names[i] == target:
        position = i
        break
print("Index of", target, "is", position)

"""
I used a sample list of names and searched for Sara.
I looped with the index and stopped at the first match.
The index was stored in position, then I printed it.
"""
