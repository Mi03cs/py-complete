text = "apple,banana,mango,grape"
parts = text.split(",")
print("Parts are:")
for item in parts:
    print(item)

"""
I started with a sample string that had commas between the fruits.
I passed a comma to split() so it would cut the string at each comma.
Then I printed each piece on its own line.
"""
