a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
x = a
y = b
while y != 0:
    x, y = y, x % y
lcm = (a * b) // x
print("LCM is:", lcm)

"""
I read two numbers and found their GCD with a while loop.
Then I multiplied both numbers and divided by the GCD to get the LCM.
Finally I printed the LCM.
"""
