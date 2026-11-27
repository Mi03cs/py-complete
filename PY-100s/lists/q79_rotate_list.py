numbers = [1, 2, 3, 4, 5]
positions = 2
positions = positions % len(numbers)
rotated = numbers[-positions:] + numbers[:-positions]
print("Rotated list:", rotated)

"""
I made a list and chose to rotate it two places to the right.
I used negative slicing to take the last part and put it in front.
Then I printed the rotated list.
"""
