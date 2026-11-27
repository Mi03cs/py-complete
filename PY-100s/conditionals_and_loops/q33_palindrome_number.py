n = int(input("Enter a number: "))
original = n
rev = 0
while n > 0:
    digit = n % 10
    rev = rev * 10 + digit
    n = n // 10
if original == rev:
    print(original, "is a palindrome")
else:
    print(original, "is not a palindrome")

"""
I saved the original number before changing it.
I built the reverse of the number using a while loop.
Then I compared the reverse with the original and printed the result.
"""
