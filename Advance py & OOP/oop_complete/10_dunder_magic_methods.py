class User:
    def __init__(self, name):
        self.name = name

    def __str__(self):
        return "User: " + self.name

    def __repr__(self):
        return "User('" + self.name + "')"

user = User("Ali")
print(str(user))
print(repr(user))

"""
Case 1 - Easy:
__str__ controls the friendly text used by print().
__repr__ controls the developer-facing text used by repr().
Both methods return strings, not printed output.
Python calls them automatically when needed.
"""

class Playlist:
    def __init__(self, songs):
        self.songs = songs

    def __len__(self):
        return len(self.songs)

    def __getitem__(self, index):
        return self.songs[index]

playlist = Playlist(["Song A", "Song B", "Song C"])
print("Songs:", len(playlist))
print("First song:", playlist[0])

"""
Case 2 - Medium:
__len__ lets len() work on a Playlist object.
__getitem__ lets square brackets work for indexing.
The object wraps a normal list and passes the work to it.
This makes the custom object feel like a built-in collection.
"""

class Money:
    def __init__(self, amount):
        self.amount = amount

    def __add__(self, other):
        return Money(self.amount + other.amount)

    def __eq__(self, other):
        return self.amount == other.amount

    def __str__(self):
        return str(self.amount)

wallet = Money(100) + Money(50)
print("Total:", wallet)
print("Same?", Money(150) == wallet)

"""
Case 3 - Advanced:
__add__ makes the plus operator work with Money objects.
It returns a new Money object instead of changing the old ones.
__eq__ makes the equality operator compare the amounts.
__str__ gives print() a clean value to show.
"""

class Timer:
    def __enter__(self):
        print("Timer started")
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        print("Timer stopped")
        return False

with Timer():
    print("Doing some work")

"""
Case 4 - Extra:
__enter__ runs when a with block starts.
__exit__ runs when the block ends, even if an error happens.
Returning False lets any error continue normally.
This is how custom objects support the with statement.
"""

class Inventory:
    def __init__(self, items):
        self.items = items

    def __iter__(self):
        return iter(self.items)

    def __contains__(self, item):
        return item in self.items

    def __len__(self):
        return len(self.items)

stock = Inventory(["book", "pen", "bag"])
print("Items:", len(stock))
print("Has pen?", "pen" in stock)
for item in stock:
    print("Item:", item)

"""
Case 5 - Industrial:
__iter__ lets a for loop walk through the inventory.
__contains__ makes the in keyword work on the object.
__len__ makes len() return the number of items.
These small hooks make a custom class feel natural to Python users.
"""
