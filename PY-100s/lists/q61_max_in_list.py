numbers = [12, 45, 7, 89, 23, 56]
largest = numbers[0]
for num in numbers:
    if num > largest:
        largest = num
print("Maximum element is:", largest)

"""
I made a sample list of numbers.
I assumed the first number was the largest and compared it with the rest.
Whenever I found a bigger number, I saved it in largest.
Then I printed the maximum.
"""
