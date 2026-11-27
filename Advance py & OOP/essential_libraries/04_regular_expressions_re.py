import re

text = "Order 123 shipped on 2026-11-28. Call 555-123-4567."
numbers = re.findall("[0-9]+", text)
print("Numbers:", numbers)

"""
Case 1 - Easy:
findall() returns every part of the text that matches a pattern.
[0-9] means any digit, and the plus means one or more digits.
So the pattern picks out 123, 2026, 11, 28, and the phone parts.
The result is a list of matching strings.
"""

log = "2026-11-28 ERROR payment failed"
match = re.search("([0-9]{4})-([0-9]{2})-([0-9]{2})", log)
if match:
    print("Full date:", match.group(0))
    print("Year:", match.group(1))
    print("Month:", match.group(2))
    print("Day:", match.group(3))

"""
Case 2 - Medium:
search() looks for the first place where the pattern fits.
Each pair of brackets creates a capture group.
group(0) is the whole match, and groups 1 to 3 are the date parts.
This is a simple way to pull fields out of a log line.
"""

text = "Email ali@example.com or call 555-123-4567"
hidden_email = re.sub("[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+[.][A-Za-z]{2,}", "[hidden]", text)
hidden_phone = re.sub("[0-9]{3}-[0-9]{3}-[0-9]{4}", "[phone]", hidden_email)
print(hidden_phone)

"""
Case 3 - Extra:
sub() replaces every match with a new piece of text.
The first pattern finds email-like strings.
The second pattern finds phone numbers in the 555-123-4567 shape.
This is useful for hiding private data before saving logs.
"""

text = "apple, banana; mango  grape"
parts = re.split("[,; ]+", text)
print("Parts:", parts)
pattern = re.compile("[A-Za-z]+")
print("Words:", pattern.findall(text))

"""
Case 4 - Advanced:
split() from the re module can split on several separators at once.
The pattern [,; ]+ means a comma, semicolon, or space, repeated.
compile() prepares a pattern so it can be reused.
findall() then returns all the word pieces.
"""

emails = ["ali@example.com", "bad-email", "sara@school.org", "mia@site"]
valid = []
pattern = re.compile("[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+[.][A-Za-z]{2,}")
for email in emails:
    if pattern.fullmatch(email):
        valid.append(email)
log = "user=ali action=login status=ok"
fields = dict(re.findall("([a-z]+)=([A-Za-z0-9]+)", log))
print("Valid emails:", valid)
print("Fields:", fields)

"""
Case 5 - Industrial:
fullmatch() checks that the whole string fits the pattern, not just a part.
That rejects addresses without a proper ending such as .com or .org.
The log pattern captures key=value pairs.
dict() turns the captured pairs into a useful dictionary.
"""
