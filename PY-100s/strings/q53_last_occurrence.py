text = "She sells sea shells by the sea shore"
sub = "sea"
position = text.rfind(sub)
print("Last occurrence is at index:", position)

"""
I used the same kind of sample sentence as before.
This time I called rfind(), which searches from the right side.
It gave the index of the last time the substring appeared.
"""
