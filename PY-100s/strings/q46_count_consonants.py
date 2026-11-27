text = "Learning Python is fun"
count = 0
for ch in text.lower():
    if ch.isalpha() and ch not in "aeiou":
        count += 1
print("Number of consonants:", count)

"""
I used a sample sentence for this program.
I looped through each letter after making the sentence lowercase.
I counted only letters that were not vowels, using isalpha() to skip spaces.
"""
