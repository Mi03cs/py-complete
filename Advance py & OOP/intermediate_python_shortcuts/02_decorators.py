def logger(func):
    def wrapper(*args, **kwargs):
        print("Calling", func.__name__)
        result = func(*args, **kwargs)
        print("Finished", func.__name__)
        return result
    return wrapper

@logger
def add(a, b):
    return a + b

print("Result:", add(2, 3))

"""
Case 1 - Easy:
A decorator is a function that takes another function and returns a new one.
logger receives add and creates a wrapper around it.
The wrapper prints before and after the real function runs.
@logger is short for add = logger(add).
"""

def repeat(times):
    def decorator(func):
        def wrapper(*args, **kwargs):
            result = None
            for _ in range(times):
                result = func(*args, **kwargs)
            return result
        return wrapper
    return decorator

@repeat(3)
def say_hi(name):
    print("Hi", name)
    return name

say_hi("Ali")

"""
Case 2 - Medium:
This decorator needs its own setting, so it has three layers.
repeat receives the number of times.
decorator receives the function, and wrapper runs it again and again.
@repeat(3) means the wrapped function runs three times.
"""

from functools import wraps

def logger(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print("Running", func.__name__)
        return func(*args, **kwargs)
    return wrapper

@logger
def greet(name):
    return "Hello " + name

print(greet("Sara"))
print("Function name:", greet.__name__)

"""
Case 3 - Advanced:
@wraps copies the original function name and details onto the wrapper.
Without it, greet.__name__ would say wrapper.
The wrapper still adds its log line before calling the real function.
This keeps debugging and help text clear.
"""

import time

def timed(func):
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        end = time.perf_counter()
        print("Time taken:", round(end - start, 4), "seconds")
        return result
    return wrapper

@timed
def slow_sum(n):
    total = 0
    for i in range(n):
        total += i
    return total

print("Sum:", slow_sum(100000))

"""
Case 4 - Extra:
This decorator measures how long the real function takes.
perf_counter() gives a precise timer reading.
We take one reading before the call and one after it.
The difference is the elapsed time, which we print.
"""

import time

def retry(attempts=3, delay=0.01):
    def decorator(func):
        def wrapper(*args, **kwargs):
            last_error = None
            for attempt in range(1, attempts + 1):
                try:
                    return func(*args, **kwargs)
                except Exception as error:
                    last_error = error
                    print("Attempt", attempt, "failed")
                    time.sleep(delay)
            raise last_error
        return wrapper
    return decorator

@retry(attempts=3, delay=0.01)
def unstable_service():
    if not hasattr(unstable_service, "calls"):
        unstable_service.calls = 0
    unstable_service.calls += 1
    if unstable_service.calls < 3:
        raise ConnectionError("Service is busy")
    return "Service responded"

print(unstable_service())

"""
Case 5 - Industrial:
Retries are common when a network service is temporarily busy.
The decorator tries the function up to three times.
If a call fails, it waits a short time and tries again.
After the last failure it raises the saved error, so problems are not hidden.
"""
