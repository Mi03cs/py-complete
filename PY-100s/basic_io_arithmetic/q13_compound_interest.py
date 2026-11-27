p = float(input("Enter principal amount: "))
r = float(input("Enter annual rate in percent: "))
t = float(input("Enter time in years: "))
amount = p * (1 + r / 100) ** t
ci = amount - p
print("Compound interest is:", ci)

"""
I took principal, rate, and time from the user.
I used the compound interest formula with the double star for the power.
I subtracted the principal from the final amount to get the interest.
Then I printed it.
"""
