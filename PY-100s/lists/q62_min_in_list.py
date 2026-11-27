numbers = [34, 8, 91, 15, 2, 67]
smallest = numbers[0]
for num in numbers:
    if num < smallest:
        smallest = num
print("Minimum element is:", smallest)

"""
I started with a sample list and took the first value as smallest.
I checked every other value and replaced smallest when I found something lower.
At the end I printed the minimum.
"""
