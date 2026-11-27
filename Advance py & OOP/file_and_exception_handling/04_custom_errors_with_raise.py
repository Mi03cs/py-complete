class InsufficientBalanceError(Exception):
    code = "insufficient_balance"

def withdraw(balance, amount):
    if amount > balance:
        raise InsufficientBalanceError("Not enough money in the account")
    return balance - amount

try:
    print("New balance:", withdraw(500, 200))
    print("New balance:", withdraw(500, 800))
except InsufficientBalanceError as error:
    print("Withdrawal failed:", error, "code:", error.code)

"""
Case 1 - Easy:
We create our own error type by inheriting from Exception.
withdraw() raises that error when the amount is too large.
The raise keyword stops the function and sends the error upward.
The except block catches only our custom error and prints the message.
"""

class InvalidAgeError(Exception):
    code = "invalid_age"

def register_user(name, age):
    if age < 18:
        raise InvalidAgeError(name + " must be at least 18")
    return {"name": name, "age": age}

try:
    print(register_user("Mia", 24))
    print(register_user("Ali", 16))
except InvalidAgeError as error:
    print("Registration failed:", error, "code:", error.code)

"""
Case 2 - Medium:
InvalidAgeError gives the age rule a clear name.
The function checks the rule before creating the user.
Raising the error keeps invalid users out of the system.
The caller handles the error and shows a friendly message.
"""

class AppError(Exception):
    status = 500

class ValidationError(AppError):
    status = 400

class NotFoundError(AppError):
    status = 404

def find_task(tasks, task_id):
    if not isinstance(task_id, int):
        raise ValidationError("Task id must be an integer")
    for task in tasks:
        if task["id"] == task_id:
            return task
    raise NotFoundError("Task not found")

tasks = [{"id": 1, "title": "Write report"}]
try:
    print(find_task(tasks, 1))
    print(find_task(tasks, 99))
except AppError as error:
    print(type(error).__name__, "status", error.status, ":", error)

"""
Case 3 - Advanced:
Here we build a small error family with a shared base class.
ValidationError and NotFoundError both inherit from AppError.
One except AppError block can catch either child error.
type(error).__name__ shows which specific error was raised.
"""

class ApiError(Exception):
    def __init__(self, message, code, details=None):
        super().__init__(message)
        self.code = code
        self.details = details or {}

def get_user(user_id):
    if user_id <= 0:
        raise ApiError("Invalid user id", 400, {"user_id": user_id})
    if user_id > 100:
        raise ApiError("User not found", 404, {"user_id": user_id})
    return {"id": user_id, "name": "User " + str(user_id)}

for uid in [5, 0, 200]:
    try:
        print(get_user(uid))
    except ApiError as error:
        print("API error", error.code, "-", error, "-", error.details)

"""
Case 4 - Extra:
A custom error can carry extra data, not just a message.
ApiError stores a code and a details dictionary.
get_user() raises different errors for different bad inputs.
The caller can read the code and details to build a proper API response.
"""

class PaymentError(Exception):
    def __init__(self, message, code="payment_failed", retry=False):
        super().__init__(message)
        self.code = code
        self.retry = retry

class PaymentService:
    def charge(self, amount):
        if amount <= 0:
            raise PaymentError("Amount must be greater than zero", "invalid_amount")
        if amount > 1000:
            raise PaymentError("Bank declined the payment", "bank_declined", True)
        return {"status": "paid", "amount": amount}

service = PaymentService()
for amount in [250, 0, 1500]:
    try:
        print(service.charge(amount))
    except PaymentError as error:
        print("Payment failed:", error.code, error, "retry:", error.retry)

"""
Case 5 - Industrial:
This payment service uses custom errors for business failures.
Each error has a machine-readable code and a retry flag.
The caller can decide whether to retry based on the flag.
This keeps error handling clear without hiding important details.
"""
