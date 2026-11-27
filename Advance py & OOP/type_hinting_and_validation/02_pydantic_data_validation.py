try:
    from pydantic import BaseModel, ConfigDict, Field, ValidationError, field_validator, model_validator
except ImportError:
    BaseModel = None

if BaseModel is None:
    print("pydantic is not installed")
else:
    class User(BaseModel):
        name: str
        age: int

    user = User(name="Ali", age="22")
    print(user)
    print("Age type:", type(user.age).__name__)

"""
Case 1 - Easy:
BaseModel turns a class into a validated data model.
We give age as text, and pydantic changes it to an integer.
The object holds clean data that is safe to use.
If pydantic is missing, the file prints a message instead of crashing.
"""

if BaseModel is None:
    print("pydantic is not installed")
else:
    class Order(BaseModel):
        item: str
        qty: int = Field(gt=0)
        price: float = Field(gt=0)

    valid = Order(item="Book", qty=2, price=20.5)
    print("Valid:", valid)
    try:
        Order(item="Book", qty=0, price=20.5)
    except ValidationError as error:
        print("Rejected:", error.errors()[0]["msg"])

"""
Case 2 - Medium:
Field(gt=0) means the value must be greater than zero.
An order with zero quantity fails validation.
ValidationError carries a list of error details.
This stops bad input before it reaches the rest of the app.
"""

if BaseModel is None:
    print("pydantic is not installed")
else:
    class Address(BaseModel):
        city: str
        pin: str

    class Customer(BaseModel):
        name: str
        address: Address

    customer = Customer(name="Mia", address={"city": "Delhi", "pin": "110001"})
    print(customer)
    print("City:", customer.address.city)
    print("As dict:", customer.model_dump())

"""
Case 3 - Advanced:
A model can contain another model as a field.
The nested dictionary for address becomes an Address object.
model_dump() converts the whole structure back to plain dictionaries.
This is useful for API payloads and stored records.
"""

if BaseModel is None:
    print("pydantic is not installed")
else:
    class Booking(BaseModel):
        email: str
        start: int
        end: int

        @field_validator("email")
        @classmethod
        def clean_email(cls, value):
            return value.strip().lower()

        @model_validator(mode="after")
        def check_dates(self):
            if self.end <= self.start:
                raise ValueError("End must be after start")
            return self

    booking = Booking(email="  ALI@Example.com ", start=10, end=12)
    print("Email:", booking.email)
    try:
        Booking(email="ali@example.com", start=12, end=10)
    except ValidationError as error:
        print("Bad range:", error.errors()[0]["msg"])

"""
Case 4 - Extra:
field_validator cleans one field before the model is finished.
model_validator runs after all fields are set.
Here the email is tidied and the date range is checked.
Custom rules live with the data instead of scattered in the app.
"""

if BaseModel is None:
    print("pydantic is not installed")
else:
    class ApiOrder(BaseModel):
        model_config = ConfigDict(populate_by_name=True, extra="forbid")
        order_id: int = Field(alias="orderId", gt=0)
        amount: float = Field(gt=0)
        note: str = ""

    payload = {"orderId": 7, "amount": 250}
    order = ApiOrder.model_validate(payload)
    print(order)
    print("Wire format:", order.model_dump(by_alias=True))
    try:
        ApiOrder.model_validate({"orderId": 8, "amount": 10, "unknown": 1})
    except ValidationError as error:
        print("Extra field blocked:", error.errors()[0]["type"])

"""
Case 5 - Industrial:
ConfigDict sets rules for the whole model.
alias lets the API use orderId while Python code uses order_id.
extra forbid rejects fields we did not expect.
by_alias=True writes the dictionary back in the API field names.
"""
