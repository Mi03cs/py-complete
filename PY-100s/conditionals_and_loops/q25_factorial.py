n = int(input("Enter a number: "))
fact = 1
for i in range(1, n + 1):
    fact = fact * i
print("Factorial of", n, "is", fact)

"""
I read a number from the user and started fact at 1.
I used a for loop from 1 up to that number and multiplied each value into fact.
At the end I printed the factorial.
"""
