n = int(input("Enter a number: "))
total = 0
while n > 0:
    digit = n % 10
    total = total + digit
    n = n // 10
print("Sum of digits is:", total)

"""
I took a number from the user and set total to zero.
In the while loop I picked the last digit with % 10 and removed it with // 10.
I kept adding the digits until the number became zero, then printed the total.
"""
