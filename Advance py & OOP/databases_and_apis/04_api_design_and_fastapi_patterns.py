import warnings
warnings.filterwarnings("ignore")

try:
    from fastapi import APIRouter, Depends, FastAPI, Header, HTTPException
    from fastapi.testclient import TestClient
    from pydantic import BaseModel, Field
except ImportError:
    APIRouter = None
    Depends = None
    FastAPI = None
    Header = None
    HTTPException = None
    TestClient = None
    BaseModel = None
    Field = None

if FastAPI is None:
    print("FastAPI is not installed")
else:
    app = FastAPI()

    @app.get("/health")
    def health():
        return {"status": "ok"}

    client = TestClient(app)
    response = client.get("/health")
    print("Status:", response.status_code)
    print("Body:", response.json())

"""
Case 1 - Easy:
A route connects a URL path to a Python function.
GET is used when the caller only wants to read data.
TestClient sends a request without starting a real web server.
status_code tells us the request worked, and json() gives the body.
"""

if FastAPI is None:
    print("FastAPI is not installed")
else:
    app = FastAPI()

    @app.get("/orders/{order_id}")
    def read_order(order_id: int, detailed: bool = False):
        order = {"id": order_id, "item": "Book"}
        if detailed:
            order["price"] = 20
        return order

    client = TestClient(app)
    print(client.get("/orders/5").json())
    print(client.get("/orders/5?detailed=true").json())

"""
Case 2 - Medium:
The part in braces becomes the order_id argument.
Type hints let FastAPI turn text from the URL into an integer.
A query string value after the question mark becomes detailed.
One route can return different detail levels from the same data.
"""

if FastAPI is None:
    print("FastAPI is not installed")
else:
    class OrderIn(BaseModel):
        item: str
        qty: int = Field(gt=0)

    app = FastAPI()

    @app.post("/orders")
    def create_order(order: OrderIn):
        return {"id": 101, "item": order.item, "qty": order.qty}

    client = TestClient(app)
    good = client.post("/orders", json={"item": "Book", "qty": 2})
    bad = client.post("/orders", json={"item": "Book", "qty": 0})
    print("Good:", good.status_code, good.json())
    print("Bad:", bad.status_code)

"""
Case 3 - Advanced:
POST is used when the caller sends data to create something.
Pydantic checks the request body before the route function runs.
Field(gt=0) rejects a quantity of zero.
A bad body returns status 422 and never reaches create_order.
"""

if FastAPI is None:
    print("FastAPI is not installed")
else:
    app = FastAPI()

    def require_key(x_api_key: str = Header(default="")):
        if x_api_key != "secret":
            raise HTTPException(status_code=401, detail="Bad API key")
        return x_api_key

    @app.get("/payments")
    def payments(api_key: str = Depends(require_key)):
        return {"api_key": api_key, "payments": [10, 20]}

    client = TestClient(app)
    blocked = client.get("/payments")
    allowed = client.get("/payments", headers={"x-api-key": "secret"})
    print("Blocked:", blocked.status_code, blocked.json())
    print("Allowed:", allowed.status_code, allowed.json())

"""
Case 4 - Extra:
Depends runs a helper before the main route function.
Header reads a value from the request headers.
HTTPException sends a clear error status to the caller.
This keeps security checks out of every route body.
"""

if FastAPI is None:
    print("FastAPI is not installed")
else:
    class UserOut(BaseModel):
        id: int
        name: str

    router = APIRouter(prefix="/v1", tags=["users"])

    @router.get("/users/{user_id}", response_model=UserOut)
    def read_user(user_id: int):
        return {"id": user_id, "name": "User " + str(user_id)}

    app = FastAPI()
    app.include_router(router)

    client = TestClient(app)
    response = client.get("/v1/users/7")
    print("Status:", response.status_code)
    print("Body:", response.json())
    print("Routes:", [getattr(route, "path", "") for route in app.routes if getattr(route, "path", None)])

"""
Case 5 - Industrial:
A router groups related routes under one prefix and tag.
response_model shapes the outgoing data and hides extra fields.
include_router attaches the group to the main app.
Version prefixes let old and new APIs live side by side.
"""
