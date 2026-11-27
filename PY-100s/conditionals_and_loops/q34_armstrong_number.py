n = int(input("Enter a number: "))
original = n
digits = len(str(n))
total = 0
while n > 0:
    digit = n % 10
    total = total + digit ** digits
    n = n // 10
if total == original:
    print(original, "is an Armstrong number")
else:
    print(original, "is not an Armstrong number")

"""
I counted the digits by turning the number into a string.
Then I raised each digit to that count and added them all in a while loop.
Finally I compared the total with the original number.
"""
