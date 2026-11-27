text = input("Enter a string: ")
clean = text.lower()
if clean == clean[::-1]:
    print(text, "is a palindrome")
else:
    print(text, "is not a palindrome")

"""
I took a string and made a lowercase copy of it.
I used slicing with -1 step to get the reverse.
I compared both versions and printed whether it was a palindrome.
"""
