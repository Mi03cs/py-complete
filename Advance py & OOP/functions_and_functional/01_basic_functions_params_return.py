def greet(name):
    return "Hello, " + name + "!"

message = greet("Sara")
print(message)

"""
Case 1 - Easy:
We define a small function called greet that takes one parameter.
Inside the function we build a greeting string and send it back with return.
Calling greet("Sara") stores the returned text in message.
Finally we print that message on the screen.
"""

def add(a, b):
    return a + b

def average(numbers):
    total = 0
    for num in numbers:
        total += num
    return total / len(numbers)

print("Sum:", add(10, 15))
print("Average:", average([70, 80, 90]))

"""
Case 2 - Medium:
Here we make two reusable functions instead of writing the same maths again.
add() takes two values and returns their sum.
average() loops through a list, adds each number, and divides by the count.
The returned values are printed by the caller.
"""

def calculate_total(prices, tax_rate):
    subtotal = 0
    for price in prices:
        subtotal += price
    tax = subtotal * tax_rate
    return round(subtotal + tax, 2)

cart = [12.5, 4.0, 9.75]
print("Total to pay:", calculate_total(cart, 0.05))

"""
Case 3 - Advanced:
This function receives a list of prices and a tax rate.
We add all prices into a subtotal with a for loop.
Then we calculate tax and add it to the subtotal.
round() keeps the final money value to two decimal places.
"""

def withdraw(balance, amount):
    if amount <= 0:
        return balance, "Amount must be positive"
    if amount > balance:
        return balance, "Not enough money"
    return balance - amount, "Withdrawal successful"

new_balance, message = withdraw(500, 120)
print("Balance:", new_balance)
print("Message:", message)
print(withdraw(500, 900))

"""
Case 4 - Extra:
A function can return more than one value by packing them into a tuple.
Each if branch returns the current balance together with a message.
The caller unpacks the tuple into new_balance and message.
The last call shows the not-enough-money path.
"""

def invoice_total(items, discount=0.0, tax=0.0):
    subtotal = 0
    for item in items:
        subtotal += item["price"] * item["qty"]
    discount_amount = subtotal * discount
    taxable = subtotal - discount_amount
    tax_amount = taxable * tax
    return {
        "subtotal": round(subtotal, 2),
        "discount": round(discount_amount, 2),
        "tax": round(tax_amount, 2),
        "total": round(taxable + tax_amount, 2)
    }

order = [{"name": "book", "price": 20, "qty": 2}, {"name": "pen", "price": 5, "qty": 3}]
print(invoice_total(order, discount=0.1, tax=0.05))

"""
Case 5 - Industrial:
This is a small billing function that returns a full result dictionary.
It loops through order items and multiplies price by quantity.
Discount is taken from the subtotal, and tax is applied after the discount.
Returning a dictionary makes each money value easy to use later.
"""
