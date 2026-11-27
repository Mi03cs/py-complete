import os
import tempfile
from pathlib import Path

current = Path.cwd()
print("Current folder:", current)
print("Folder name:", current.name)
print("Python file count:", len(list(current.glob("*.py"))))

"""
Case 1 - Easy:
Path.cwd() gives the folder where the program is running.
current.name shows only the last part of that path.
glob("*.py") finds Python files directly inside the folder.
Wrapping it in list() lets us count the matches.
"""

with tempfile.TemporaryDirectory() as tmp:
    base = Path(tmp)
    (base / "notes.txt").write_text("hello", encoding="utf-8")
    (base / "data").mkdir()
    (base / "data" / "report.csv").write_text("a,b\n1,2\n", encoding="utf-8")
    for path in base.rglob("*"):
        print(path.relative_to(base))

"""
Case 2 - Medium:
We create a temporary project folder for the example.
Path objects can be joined with the slash operator.
rglob("*") searches inside subfolders as well.
relative_to() prints clean paths without the long temporary prefix.
"""

with tempfile.TemporaryDirectory() as tmp:
    file_path = Path(tmp) / "report.final.csv"
    print("Name:", file_path.name)
    print("Stem:", file_path.stem)
    print("Suffix:", file_path.suffix)
    print("Parent:", file_path.parent.name)
    print("Exists?", file_path.exists())

"""
Case 3 - Advanced:
A Path object knows the parts of a file name.
name is the full file name, while stem is the name without the last suffix.
suffix gives the extension such as .csv.
exists() checks the disk without opening the file.
"""

key = "LEARN_SHOP_MODE"
old = os.environ.get(key)
os.environ[key] = "testing"
print("Mode:", os.environ.get(key))
print("Missing key:", os.environ.get("LEARN_NOT_SET_KEY", "default"))
if old is None:
    del os.environ[key]
else:
    os.environ[key] = old

"""
Case 4 - Extra:
Environment variables are read through os.environ.
We set a temporary key so the example has something to read.
get() accepts a default value for keys that are missing.
At the end we restore the old value so we do not leave a mess.
"""

with tempfile.TemporaryDirectory() as tmp:
    project = Path(tmp)
    (project / "logs").mkdir()
    (project / "logs" / "app.log").write_text("started\n", encoding="utf-8")
    (project / "config.json").write_text('{"mode": "test"}', encoding="utf-8")
    log_files = list(project.rglob("*.log"))
    print("Project root:", project.name)
    print("Log files:", [path.name for path in log_files])
    print("Config exists:", (project / "config.json").exists())
    print("Home folder:", Path.home().name)

"""
Case 5 - Industrial:
This case sets up a small project tree with logs and config.
rglob finds log files no matter how deep they are.
Path.home() gives the current user home folder.
These tools help programs find files without hard-coded path strings.
"""
