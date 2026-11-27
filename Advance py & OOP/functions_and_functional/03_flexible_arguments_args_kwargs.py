def total(*numbers):
    result = 0
    for num in numbers:
        result += num
    return result

print("Total:", total(10, 20, 30))
print("Total:", total(5, 15))

"""
Case 1 - Easy:
The star before numbers lets the function accept any number of positional values.
Inside the function, numbers is a tuple of all the values that were passed.
We add each value with a simple for loop.
This avoids writing a separate function for two, three, or ten numbers.
"""

def build_profile(**details):
    profile = {}
    for key in details:
        profile[key] = details[key]
    return profile

user = build_profile(name="Ali", age=22, city="Delhi")
print(user)

"""
Case 2 - Medium:
The double star collects keyword arguments into a dictionary.
Each keyword becomes a key and each value becomes the matching value.
We copy the details into a new profile dictionary.
This is handy for optional fields that may change from user to user.
"""

def place_order(customer, *items, **options):
    print("Customer:", customer)
    print("Items:", items)
    print("Options:", options)
    print("Total items:", len(items))

place_order("Sara", "book", "pen", express=True, gift_wrap=False)

"""
Case 3 - Advanced:
This function combines normal parameters, star arguments, and double-star arguments.
customer takes the first value, and the rest of the positional values go into items.
Keyword values such as express and gift_wrap go into options.
Python fills each part based on how the call is written.
"""

def calculate_bill(*prices, tax=0.0):
    subtotal = sum(prices)
    return round(subtotal + subtotal * tax, 2)

cart = [12.5, 7.0, 3.5]
print("Bill:", calculate_bill(*cart, tax=0.05))

"""
Case 4 - Extra:
The function accepts any number of prices through star arguments.
sum() adds all the prices that were collected in the tuple.
tax is a keyword-only value because it comes after the star.
Calling with *cart unpacks the list into separate price arguments.
"""

def create_user(name, **fields):
    allowed = {"email", "age", "city", "role"}
    clean = {}
    for key in fields:
        if key in allowed:
            clean[key] = fields[key]
    return {"name": name, **clean}

payload = {"name": "Mia", "email": "mia@example.com", "age": 24, "admin": True}
print(create_user(**payload))

"""
Case 5 - Industrial:
This function receives a name and any extra keyword fields.
Only keys inside the allowed set are copied into the clean dictionary.
Unknown fields such as admin are ignored instead of being stored.
The final dictionary is built by unpacking the clean fields.
"""
