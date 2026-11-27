a = float(input("Enter first number: "))
b = float(input("Enter second number: "))
c = float(input("Enter third number: "))
if a >= b and a >= c:
    largest = a
elif b >= a and b >= c:
    largest = b
else:
    largest = c
print("Maximum is:", largest)

"""
I asked the user for three numbers.
I compared them with each other using if and elif.
The biggest one was saved in largest, and then I printed it.
"""
