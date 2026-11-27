n = int(input("Enter a number: "))
rev = 0
while n > 0:
    digit = n % 10
    rev = rev * 10 + digit
    n = n // 10
print("Reversed number is:", rev)

"""
I read a number from the user and kept rev at zero.
Each time I took the last digit and added it to rev after multiplying rev by 10.
I removed the last digit from the number until it was empty, then printed rev.
"""
