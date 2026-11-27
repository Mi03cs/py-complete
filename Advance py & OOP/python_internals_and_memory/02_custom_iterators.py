from itertools import islice

class Counter:
    def __init__(self, limit):
        self.current = 0
        self.limit = limit

    def __iter__(self):
        return self

    def __next__(self):
        if self.current >= self.limit:
            raise StopIteration
        value = self.current
        self.current += 1
        return value

for number in Counter(3):
    print(number)

"""
Case 1 - Easy:
__iter__ returns the iterator object itself.
__next__ gives the next value each time the loop asks for one.
StopIteration tells the loop that there is nothing left.
This is the basic protocol behind every for loop.
"""

class PageNumbers:
    def __init__(self, start, end):
        self.current = start
        self.end = end

    def __iter__(self):
        return self

    def __next__(self):
        if self.current > self.end:
            raise StopIteration
        page = "page-" + str(self.current)
        self.current += 1
        return page

for page in PageNumbers(1, 3):
    print(page)

"""
Case 2 - Medium:
This iterator produces page names instead of plain numbers.
The start and end values are stored on the object.
Each call increases current before returning the next page.
The for loop stops when __next__ raises StopIteration.
"""

class Scores:
    def __init__(self, values):
        self.values = values

    def __iter__(self):
        for value in self.values:
            yield value * 2

scores = Scores([10, 20, 30])
print("Doubled:", list(scores))
print("Again:", list(scores))

"""
Case 3 - Advanced:
Using yield inside __iter__ is a short way to build an iterator.
Each yielded value is doubled before it reaches the caller.
list() runs the iterator and collects its values.
The iterator can be used again because __iter__ starts a fresh loop.
"""

class EndlessIds:
    def __init__(self):
        self.current = 1

    def __iter__(self):
        return self

    def __next__(self):
        value = self.current
        self.current += 1
        return value

ids = EndlessIds()
print("First five:", list(islice(ids, 5)))
print("Next two:", list(islice(ids, 2)))

"""
Case 4 - Extra:
This iterator never raises StopIteration because it has no end.
islice takes only the number of values we ask for.
The object remembers its position between the two calls.
Endless iterators are useful for ids, streams, and sensors.
"""

class ApiPaginator:
    def __init__(self, pages):
        self.pages = pages
        self.index = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.index >= len(self.pages):
            raise StopIteration
        page = self.pages[self.index]
        self.index += 1
        return page["items"]

pages = [
    {"items": [{"id": 1}, {"id": 2}]},
    {"items": [{"id": 3}]}
]
paginator = ApiPaginator(pages)
for items in paginator:
    print("Page ids:", [item["id"] for item in items])

"""
Case 5 - Industrial:
A paginator hides the details of page numbers from the caller.
Each __next__ returns one page of items.
The loop simply asks for pages until StopIteration.
This is how large API results are often streamed in production.
"""
