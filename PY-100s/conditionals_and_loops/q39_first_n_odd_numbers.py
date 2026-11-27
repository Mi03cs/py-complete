n = int(input("How many odd numbers? "))
count = 0
num = 1
while count < n:
    print(num, end=" ")
    num += 2
    count += 1
print()

"""
I took a count from the user.
I began with 1 and kept adding 2 to get the next odd number.
The loop printed exactly n odd numbers.
"""
