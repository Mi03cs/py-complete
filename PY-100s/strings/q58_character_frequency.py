text = input("Enter a string: ")
freq = {}
for ch in text:
    if ch in freq:
        freq[ch] += 1
    else:
        freq[ch] = 1
for ch in freq:
    print(ch, ":", freq[ch])

"""
I took a string and made an empty dictionary.
I checked each character and increased its count in the dictionary.
At the end I printed every character with its frequency.
"""
