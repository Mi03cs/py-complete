from typing import Callable, Dict, Generic, Iterable, List, Optional, Protocol, TypeVar, TypedDict, Union

def add(a: int, b: int) -> int:
    return a + b

total = add(10, 20)
print("Total:", total)
print("Hints:", add.__annotations__)

"""
Case 1 - Easy:
The colon after a parameter names the expected type.
The arrow after the brackets names the return type.
Python does not enforce these hints while the code runs.
Tools and teammates use them to understand the function quickly.
"""

def student_info(name: str, age: Optional[int] = None) -> Dict[str, Union[str, int]]:
    info = {"name": name}
    if age is not None:
        info["age"] = age
    return info

print(student_info("Ali", 22))
print(student_info("Sara"))
print("Empty list hint:", List[int])

"""
Case 2 - Medium:
Optional[int] means an int or None.
The return hint says the dictionary holds strings or integers.
Union[str, int] lists the possible value types.
List[int] is the older style for a list of integers.
"""

def total_score(scores: Iterable[float]) -> float:
    total = 0.0
    for score in scores:
        total += score
    return total

def apply(fn: Callable[[int], int], value: int) -> int:
    return fn(value)

print("Score:", total_score([10, 20.5, 30]))
print("Applied:", apply(lambda n: n * 2, 7))

"""
Case 3 - Advanced:
Iterable[float] accepts any object we can loop over.
Callable[[int], int] describes a function taking an int and returning an int.
The score function works with a list or any other iterable.
These hints make shared helper functions easier to use correctly.
"""

T = TypeVar("T")

class Box(Generic[T]):
    def __init__(self, value: T):
        self.value = value

    def get(self) -> T:
        return self.value

number_box = Box(10)
text_box = Box("hello")
print("Number:", number_box.get())
print("Text:", text_box.get())
print("Same class?", type(number_box) is type(text_box))

"""
Case 4 - Extra:
TypeVar is a placeholder for a type chosen later.
Generic[T] lets Box keep that type inside its methods.
One Box can hold a number and another can hold text.
Editors can still check that get returns the right kind of value.
"""

class UserRow(TypedDict):
    id: int
    name: str
    active: bool

class Repository(Protocol):
    def find(self, item_id: int) -> UserRow:
        raise NotImplementedError

class UserRepository:
    def find(self, item_id: int) -> UserRow:
        return {"id": item_id, "name": "User " + str(item_id), "active": True}

def show(repo: Repository) -> str:
    return repo.find(1)["name"]

row = UserRepository()
print("Name:", show(row))
print("Typed dict keys:", list(UserRow.__annotations__))

"""
Case 5 - Industrial:
TypedDict describes the shape of a dictionary with named fields.
Protocol describes the methods an object must provide.
UserRepository does not inherit from Repository, but it still matches it.
This gives flexible typing without forcing a class hierarchy.
"""
