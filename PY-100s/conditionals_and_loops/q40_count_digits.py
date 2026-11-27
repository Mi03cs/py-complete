n = int(input("Enter a number: "))
count = len(str(abs(n)))
print("Number of digits:", count)

"""
I read a number from the user.
I turned it into a string with abs() so the minus sign would not be counted.
Then I used len() to count the digits and printed the answer.
"""
