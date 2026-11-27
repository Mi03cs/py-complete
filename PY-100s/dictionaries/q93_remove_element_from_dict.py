student = {"name": "Ali", "age": 20, "course": "Python", "marks": 85}
removed = student.pop("marks")
print("Removed value:", removed)
print("Updated dictionary:", student)

"""
I made a dictionary with a few details about a student.
I used pop() with the key marks to remove that pair and keep its value.
Then I printed the removed value and the remaining dictionary.
"""
