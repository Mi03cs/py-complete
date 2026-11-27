text = "banana"
freq = {}
for ch in text:
    freq[ch] = freq.get(ch, 0) + 1
best = ""
best_count = 0
for ch in freq:
    if freq[ch] > best_count:
        best = ch
        best_count = freq[ch]
print("Most frequent character is:", best)

"""
I counted each character of the sample word in a dictionary.
Then I went through the counts and kept the character with the biggest count.
Finally I printed that character.
"""
