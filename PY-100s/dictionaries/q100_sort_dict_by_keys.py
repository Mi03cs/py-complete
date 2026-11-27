marks = {"math": 80, "science": 75, "english": 88, "computer": 90}
sorted_keys = sorted(marks)
sorted_dict = {}
for key in sorted_keys:
    sorted_dict[key] = marks[key]
print("Dictionary sorted by keys:", sorted_dict)

"""
I took a dictionary of subject marks.
I used sorted() on the dictionary to get its keys in alphabetical order.
Then I built a new dictionary in that order and printed it.
"""
