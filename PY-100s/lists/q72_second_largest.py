numbers = [25, 60, 12, 80, 45, 80, 33]
numbers.sort()
second = None
for i in range(len(numbers) - 2, -1, -1):
    if numbers[i] != numbers[-1]:
        second = numbers[i]
        break
print("Second largest element is:", second)

"""
I sorted the list from small to large.
I started from the end and skipped any value equal to the largest.
The first different value was the second largest, and I printed it.
"""
