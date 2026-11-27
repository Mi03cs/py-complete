year = int(input("Enter a year: "))
if year % 400 == 0:
    print(year, "is a leap year")
elif year % 100 == 0:
    print(year, "is not a leap year")
elif year % 4 == 0:
    print(year, "is a leap year")
else:
    print(year, "is not a leap year")

"""
I took a year from the user.
A year is a leap year if it divides by 400, or by 4 but not by 100.
I checked those cases one by one with if and elif.
Then I printed the answer.
"""
