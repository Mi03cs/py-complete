def create_profile(name, age, city):
    return name + " is " + str(age) + " years old and lives in " + city

print(create_profile("Ali", 22, "Delhi"))
print(create_profile(city="Mumbai", name="Sara", age=21))

"""
Case 1 - Easy:
The function has three normal parameters.
The first call passes values by position, in the same order as the parameters.
The second call uses keyword names, so the order does not matter.
Python matches each keyword to the correct parameter.
"""

def order_pizza(size, toppings="cheese", extra_cheese=False):
    order = size + " pizza with " + toppings
    if extra_cheese:
        order += " and extra cheese"
    return order

print(order_pizza("medium"))
print(order_pizza("large", "mushroom"))
print(order_pizza("small", extra_cheese=True))

"""
Case 2 - Medium:
Here the last two parameters have default values.
If the caller does not give toppings, the function uses cheese.
extra_cheese is a True or False flag with a default of False.
Callers can skip defaults or change only the option they need.
"""

def book_ticket(name, /, seat, *, meal=False, window=True):
    ticket = name + " booked seat " + seat
    if meal:
        ticket += " with meal"
    if window:
        ticket += " near window"
    return ticket

print(book_ticket("Ali", "A12"))
print(book_ticket("Sara", seat="B7", meal=True, window=False))

"""
Case 3 - Advanced:
The slash marks name as positional-only, so it cannot be passed by keyword.
The star marks meal and window as keyword-only options.
seat can still be passed by position or by keyword.
This gives the function a clear and safe public interface.
"""

def create_account(username, password, role="user", active=True, **settings):
    account = {
        "username": username,
        "password": password,
        "role": role,
        "active": active,
        "settings": settings
    }
    return account

print(create_account("ali99", "secret123", theme="dark", language="en"))

"""
Case 4 - Extra:
The first four parameters are normal, with defaults for role and active.
The double star collects any extra keyword arguments into a dictionary.
Those extra settings are stored under the settings key.
This pattern is useful when a function has many optional settings.
"""

def send_email(to, subject, body, *, cc=None, bcc=None, priority="normal"):
    cc = list(cc) if cc else []
    bcc = list(bcc) if bcc else []
    return {
        "to": to,
        "subject": subject,
        "body": body,
        "cc": cc,
        "bcc": bcc,
        "priority": priority
    }

email = send_email("sara@example.com", "Order shipped", "Your order is on the way", cc=["manager@example.com"], priority="high")
print(email)

"""
Case 5 - Industrial:
This function models a safe email builder with required and optional parts.
cc and bcc default to None so we never use a shared mutable default list.
Inside the function we create a fresh list only when a value was passed.
Keyword-only options make calls easier to read at the call site.
"""
