import importlib
import runpy
import sys
import tempfile
from pathlib import Path

with tempfile.TemporaryDirectory() as tmp:
    package = Path(tmp) / "shop_basic"
    package.mkdir()
    (package / "__init__.py").write_text("", encoding="utf-8")
    (package / "helpers.py").write_text(
        "\n".join([
            "def greet(name):",
            "    return 'Hello ' + name"
        ]),
        encoding="utf-8"
    )
    sys.path.insert(0, tmp)
    helpers = importlib.import_module("shop_basic.helpers")
    print(helpers.greet("Ali"))
    sys.path.remove(tmp)

"""
Case 1 - Easy:
A module is one .py file, and a package is a folder of modules.
The empty __init__.py marks shop_basic as a package.
import_module loads helpers.py so we can call greet().
The temporary folder keeps this example self-contained.
"""

with tempfile.TemporaryDirectory() as tmp:
    package = Path(tmp) / "shop_pricing"
    package.mkdir()
    (package / "__init__.py").write_text(
        "\n".join([
            "from .pricing import total",
            "__all__ = ['total']"
        ]),
        encoding="utf-8"
    )
    (package / "pricing.py").write_text(
        "\n".join([
            "def total(items):",
            "    return sum(items)"
        ]),
        encoding="utf-8"
    )
    sys.path.insert(0, tmp)
    shop = importlib.import_module("shop_pricing")
    print("Total:", shop.total([10, 20, 30]))
    print("Exports:", shop.__all__)
    sys.path.remove(tmp)

"""
Case 2 - Medium:
__init__.py can pull functions up so callers write shorter imports.
The dot in .pricing means the module sits inside the same package.
__all__ lists the names meant for outside code.
This keeps the package interface clear when the folder grows.
"""

with tempfile.TemporaryDirectory() as tmp:
    package = Path(tmp) / "geometry_main"
    package.mkdir()
    (package / "__init__.py").write_text("", encoding="utf-8")
    (package / "rects.py").write_text(
        "\n".join([
            "def area(width, height):",
            "    return width * height",
            "",
            "if __name__ == '__main__':",
            "    print('module run directly', area(3, 4))"
        ]),
        encoding="utf-8"
    )
    sys.path.insert(0, tmp)
    rects = importlib.import_module("geometry_main.rects")
    print("Imported area:", rects.area(3, 4))
    sys.modules.pop("geometry_main.rects", None)
    runpy.run_module("geometry_main.rects", run_name="__main__")
    sys.path.remove(tmp)

"""
Case 3 - Advanced:
The main guard runs code only when the file is started directly.
When imported, only the area function is available to us.
run_module with run_name __main__ runs the file as a script.
This lets one file be both a reusable module and a small tool.
"""

with tempfile.TemporaryDirectory() as tmp:
    package = Path(tmp) / "report_space"
    package.mkdir()
    (package / "formatter.py").write_text(
        "\n".join([
            "def title(text):",
            "    return text.upper()"
        ]),
        encoding="utf-8"
    )
    sys.path.insert(0, tmp)
    space = importlib.import_module("report_space")
    formatter = importlib.import_module("report_space.formatter")
    print("Title:", formatter.title("daily sales"))
    print("Package path:", list(space.__path__))
    sys.path.remove(tmp)

"""
Case 4 - Extra:
This package has no __init__.py, so Python treats it as a namespace package.
Namespace packages let parts of one package live in different folders.
Importing report_space.formatter still works normally.
This is useful for large plugin systems and shared company libraries.
"""

with tempfile.TemporaryDirectory() as tmp:
    package = Path(tmp) / "payments_sdk"
    package.mkdir()
    (package / "__init__.py").write_text(
        "\n".join([
            "from .client import Client",
            "__all__ = ['Client']"
        ]),
        encoding="utf-8"
    )
    (package / "client.py").write_text(
        "\n".join([
            "class Client:",
            "    def __init__(self, token):",
            "        self.token = token",
            "",
            "    def charge(self, amount):",
            "        return 'charged ' + str(amount)"
        ]),
        encoding="utf-8"
    )
    sys.path.insert(0, tmp)
    sdk = importlib.import_module("payments_sdk")
    client = sdk.Client("test-token")
    print("Action:", client.charge(250))
    print("Exports:", sdk.__all__)
    sys.path.remove(tmp)

"""
Case 5 - Industrial:
An SDK package exposes a small public surface through __init__.py.
Callers only need to know Client, not where client.py is stored.
Relative imports let internal files move without changing outside code.
This is how libraries keep a stable public API as they grow.
"""
