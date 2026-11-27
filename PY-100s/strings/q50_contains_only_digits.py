text = input("Enter something: ")
if text.isdigit():
    print("The string contains only digits")
else:
    print("The string does not contain only digits")

"""
I took a string from the user.
I used the isdigit() method, which is True only when every character is a number.
Then I printed a message based on the result.
"""
