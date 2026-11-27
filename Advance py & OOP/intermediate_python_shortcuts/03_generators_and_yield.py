def countdown(n):
    while n > 0:
        yield n
        n -= 1

for number in countdown(5):
    print(number)

"""
Case 1 - Easy:
A generator uses yield instead of return.
Each yield gives one value and pauses the function.
The next loop round continues from the same place.
This produces values one at a time instead of building a full list.
"""

def square_numbers(numbers):
    for num in numbers:
        yield num * num

squares = square_numbers([1, 2, 3, 4])
for value in squares:
    print(value)

"""
Case 2 - Medium:
The generator receives a list and walks through it.
Each number is squared and handed back with yield.
The caller receives one square at a time.
This is useful when the input is large and we do not want a big list.
"""

def even_numbers():
    n = 0
    while True:
        yield n
        n += 2

from itertools import islice
first_five = list(islice(even_numbers(), 5))
print("First five even numbers:", first_five)

"""
Case 3 - Advanced:
even_numbers is an infinite generator because its while loop never ends.
yield pauses it after every even number.
islice takes only the first five values from the generator.
This lets us use an endless source safely.
"""

def read_lines(lines):
    for line in lines:
        clean = line.strip()
        if clean:
            yield clean

raw_lines = ["first", "  ", "second", "third", "   "]
for line in read_lines(raw_lines):
    print("Line:", line)

"""
Case 4 - Extra:
This generator cleans input lines as they move through.
strip() removes extra spaces, and empty lines are skipped.
Only useful lines are yielded to the caller.
This pattern is common when reading logs or large text files.
"""

def fetch_pages(pages):
    for page in pages:
        for record in page:
            yield record

def paid_records(records):
    for record in records:
        if record["status"] == "paid":
            yield record

pages = [
    [{"id": 1, "status": "paid"}, {"id": 2, "status": "cancelled"}],
    [{"id": 3, "status": "paid"}, {"id": 4, "status": "paid"}]
]
paid = paid_records(fetch_pages(pages))
for record in paid:
    print("Paid record:", record["id"])

"""
Case 5 - Industrial:
One generator flattens pages of records into a single stream.
A second generator keeps only the paid records.
The two generators connect like a small processing pipeline.
Records are handled one at a time, which keeps memory use low.
"""
