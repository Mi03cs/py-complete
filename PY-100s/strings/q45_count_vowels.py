text = input("Enter a string: ")
count = 0
for ch in text.lower():
    if ch in "aeiou":
        count += 1
print("Number of vowels:", count)

"""
I read a string and changed it to lowercase so checking would be easier.
I looked at each character in a for loop.
Whenever the character was a, e, i, o, or u, I added one to count.
"""
