counter = 10

def show_counter():
    local_copy = counter + 5
    print("Inside function:", local_copy)

show_counter()
print("Outside function:", counter)

"""
Case 1 - Easy:
counter is created at the top level, so it is a global variable.
Inside the function we read that global value and store a local copy.
local_copy only exists while the function is running.
The outside counter is unchanged because we never assigned to it.
"""

visits = 0

def record_visit():
    global visits
    visits += 1
    return visits

print(record_visit())
print(record_visit())
print("Total visits:", visits)

"""
Case 2 - Medium:
visits starts as a global counter.
The global keyword tells Python that we want to change that outside variable.
Each call adds one to the same counter.
The final print shows the shared total.
"""

def make_counter():
    count = 0
    def increment():
        nonlocal count
        count += 1
        return count
    return increment

counter = make_counter()
print(counter())
print(counter())
print(counter())

"""
Case 3 - Advanced:
make_counter creates a local count and returns an inner function.
nonlocal lets the inner function change count from the outer function.
Each call keeps the same saved count instead of starting from zero.
This is a closure, and it avoids using a global variable.
"""

def apply_discount(price, rate):
    final_price = price - price * rate
    return final_price

price = 1000
print("Before:", price)
print("After:", apply_discount(price, 0.2))
print("Still same outside:", price)

"""
Case 4 - Extra:
The function receives price as a parameter, which is a local name.
It calculates a new final_price without touching the outside variable.
Numbers are passed by value in this situation, so the original stays safe.
This makes the function predictable and easy to test.
"""

APP_NAME = "ShopEasy"
DEFAULT_TAX = 0.05

def build_receipt(total):
    tax = total * DEFAULT_TAX
    return APP_NAME + " receipt: total " + str(total) + ", tax " + str(round(tax, 2))

print(build_receipt(200))
print("App name from module scope:", APP_NAME)

"""
Case 5 - Industrial:
APP_NAME and DEFAULT_TAX are module-level constants that the function reads.
tax is a local variable, so it cannot clash with other functions.
We do not use global to change constants because that makes code harder to follow.
Reading shared settings and keeping work local is a clean production habit.
"""
