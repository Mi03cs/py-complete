a = float(input("Enter the dividend: "))
b = float(input("Enter the divisor: "))
if b != 0:
    result = a / b
    print("Quotient is:", result)
else:
    print("Cannot divide by zero")

"""
I read the dividend and divisor from the user as decimal numbers.
Before dividing I checked that the divisor was not zero.
If it was safe, I used the slash operator and printed the quotient.
"""
