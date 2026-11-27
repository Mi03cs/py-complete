a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
while b != 0:
    a, b = b, a % b
print("GCD is:", a)

"""
I took two numbers from the user.
I used the Euclidean method, replacing the pair with b and the remainder until b became zero.
The last non-zero value in a was the greatest common divisor.
"""
