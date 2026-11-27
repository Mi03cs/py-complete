import gc
import sys
import tracemalloc
import weakref

name = "Ali"
print("Ref count:", sys.getrefcount(name) - 1)
other = name
print("After another name:", sys.getrefcount(name) - 1)

"""
Case 1 - Easy:
Python keeps a count of references to each object.
Assigning the same string to another name adds one reference.
getrefcount adds a temporary reference of its own, so we subtract one.
This helps explain when objects can be freed.
"""

class Node:
    def __init__(self, name):
        self.name = name
        self.next = None

first = Node("a")
second = Node("b")
first.next = second
second.next = first
print("Before collect:", gc.collect())
del first
del second
print("Collected objects:", gc.collect())

"""
Case 2 - Medium:
Two nodes point at each other, creating a reference cycle.
Reference counting alone cannot free a cycle.
gc.collect() asks the cyclic garbage collector to clean it up.
The returned number is how many objects it removed.
"""

class Sensor:
    def __init__(self, name):
        self.name = name

sensor = Sensor("temperature")
ref = weakref.ref(sensor)
print("Alive:", ref() is not None)
del sensor
print("After delete:", ref() is None)

"""
Case 3 - Advanced:
A weak reference points to an object without keeping it alive.
Calling ref() gives the object back while it still exists.
After the strong name is deleted, the object is freed.
Weak references are useful for caches and observer lists.
"""

tracemalloc.start()
items = []
for i in range(5000):
    items.append(str(i))
current, peak = tracemalloc.get_traced_memory()
print("Current KB:", round(current / 1024, 1))
print("Peak KB:", round(peak / 1024, 1))
tracemalloc.stop()

"""
Case 4 - Extra:
tracemalloc tracks memory used by Python allocations.
We build a list of five thousand strings inside the tracking window.
current is memory still in use, and peak is the highest point reached.
This helps find code that uses too much memory.
"""

class Cache:
    def __init__(self):
        self.items = weakref.WeakValueDictionary()

    def add(self, key, value):
        self.items[key] = value

cache = Cache()
report = type("Report", (), {"name": "daily"})()
cache.add("daily", report)
print("Found:", cache.items.get("daily") is report)
del report
print("After delete:", cache.items.get("daily"))
print("Manual collection:", gc.collect())

"""
Case 5 - Industrial:
WeakValueDictionary removes entries when nobody else holds the value.
The cache does not keep reports alive by itself.
After the strong name is deleted, the cache entry disappears.
This avoids memory leaks in long-running services.
"""
