dict1 = {"a": 1, "b": 2}
dict2 = {"c": 3, "d": 4}
merged = {}
for key in dict1:
    merged[key] = dict1[key]
for key in dict2:
    merged[key] = dict2[key]
print("Merged dictionary:", merged)

"""
I made two small dictionaries with different keys.
I copied every pair from the first one into a new dictionary.
Then I added the pairs from the second one and printed the result.
"""
