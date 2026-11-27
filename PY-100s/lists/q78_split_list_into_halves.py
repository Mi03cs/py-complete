numbers = [11, 22, 33, 44, 55, 66]
mid = len(numbers) // 2
first_half = numbers[:mid]
second_half = numbers[mid:]
print("First half:", first_half)
print("Second half:", second_half)

"""
I took a list with an even number of items.
I found the middle index by dividing the length by 2.
Then I used slicing to make two halves and printed both.
"""
