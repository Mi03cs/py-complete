scores = [88, 92, 88, 75, 92, 60, 75]
unique_scores = set(scores)
print("All scores:", scores)
print("Unique scores:", unique_scores)
print("Number of unique scores:", len(unique_scores))
print("Did anyone score 92?", 92 in unique_scores)

"""
Case 1 - Easy:
First we keep the raw scores in a list where some values repeat.
Then set(scores) builds a set, and a set keeps only one copy of each value.
We use len() to count the unique scores and the in keyword to test for 92.
The printed set may look unordered because sets do not keep positions.
"""

attendees = {"Ali", "Sara", "John"}
attendees.add("Mia")
attendees.add("Ali")
attendees.discard("John")
print("Final attendees:", attendees)
print("Total present:", len(attendees))
print("Is Sara present?", "Sara" in attendees)

"""
Case 2 - Medium:
We start with a small set of people who came to class.
add() puts a new name in the set, and a repeated name is simply ignored.
discard() removes John without crashing if the name is missing.
Finally we count the members and check one name with in.
"""

raw_tags = [" Python ", "python", "Data", " data ", "AI", "ai "]
clean_tags = set()
for tag in raw_tags:
    fixed = tag.strip().lower()
    clean_tags.add(fixed)
print("Clean tags:", clean_tags)
print("Tag count:", len(clean_tags))

"""
Case 3 - Advanced:
The raw tags have extra spaces and different capital letters.
Inside the loop we clean each tag with strip() and lower().
Then we add the clean version to an empty set.
The set removes the duplicates that appear after cleaning.
"""

visits = ["u1", "u2", "u1", "u3", "u2", "u4", "u3"]
seen = set()
unique_visits = []
for user in visits:
    if user not in seen:
        seen.add(user)
        unique_visits.append(user)
print("Unique visits in order:", unique_visits)
print("Unique user count:", len(seen))

"""
Case 4 - Extra:
We have a list of visit records with the same user appearing again.
The set gives us fast membership checks, while the list keeps the first-seen order.
Only a user who is not in seen is added to both the set and the list.
This is a common way to remove duplicates without losing order.
"""
