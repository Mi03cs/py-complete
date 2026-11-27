n = int(input("How many even numbers? "))
count = 0
num = 2
while count < n:
    print(num, end=" ")
    num += 2
    count += 1
print()

"""
I asked how many even numbers the user wanted.
I started at 2 and increased it by 2 each time in a while loop.
I stopped when I had printed the requested count.
"""
