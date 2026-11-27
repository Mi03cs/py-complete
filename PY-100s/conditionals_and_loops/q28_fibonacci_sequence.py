n = int(input("How many terms? "))
a = 0
b = 1
count = 0
while count < n:
    print(a, end=" ")
    next_term = a + b
    a = b
    b = next_term
    count += 1
print()

"""
I asked the user how many terms they wanted.
I started with a as 0 and b as 1, then printed a and moved the values forward.
The while loop repeated until I had printed the requested number of terms.
"""
