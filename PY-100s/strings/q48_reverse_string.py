text = input("Enter a string: ")
rev = ""
for ch in text:
    rev = ch + rev
print("Reversed string:", rev)

"""
I read a string from the user and kept an empty result.
I went through each character and added it to the front of the result.
At the end the result was the string in reverse order.
"""
