text = "   hello world   "
clean = text.strip()
print("Before:", repr(text))
print("After:", repr(clean))

"""
I took a sample string that had extra spaces on both sides.
I used strip() to remove the spaces at the start and the end.
I printed both versions with repr() so the spaces were easy to see.
"""
