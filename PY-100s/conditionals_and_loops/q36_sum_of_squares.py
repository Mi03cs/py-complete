n = int(input("Enter n: "))
total = 0
for i in range(1, n + 1):
    total = total + i * i
print("Sum of squares is:", total)

"""
I asked the user for n.
In a for loop I squared every number from 1 to n and added it to total.
After the loop I printed the sum of squares.
"""
