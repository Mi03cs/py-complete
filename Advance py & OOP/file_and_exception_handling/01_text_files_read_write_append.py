import tempfile
from pathlib import Path

with tempfile.TemporaryDirectory() as tmp:
    file_path = Path(tmp) / "notes.txt"
    file_path.write_text("First note\nSecond note\n", encoding="utf-8")
    content = file_path.read_text(encoding="utf-8")
    print("File content:")
    print(content)

"""
Case 1 - Easy:
We create a temporary folder so the example leaves no files behind.
Path joins the folder with the file name notes.txt.
write_text() writes the string to the file, and read_text() reads it back.
The with block removes the temporary folder when it ends.
"""

with tempfile.TemporaryDirectory() as tmp:
    log_path = Path(tmp) / "app.log"
    log_path.write_text("App started\n", encoding="utf-8")
    with open(log_path, "a", encoding="utf-8") as file:
        file.write("User logged in\n")
        file.write("Report exported\n")
    print(log_path.read_text(encoding="utf-8"))

"""
Case 2 - Medium:
First we create a log file with one starting line.
The mode a opens the file for appending without deleting old text.
The with statement closes the file automatically after the block.
Reading the file shows the old line plus the two new lines.
"""

with tempfile.TemporaryDirectory() as tmp:
    file_path = Path(tmp) / "tasks.txt"
    file_path.write_text("Buy milk\nFinish report\nCall Ali\n", encoding="utf-8")
    line_count = 0
    word_count = 0
    with open(file_path, "r", encoding="utf-8") as file:
        for line in file:
            line_count += 1
            word_count += len(line.split())
    print("Lines:", line_count)
    print("Words:", word_count)

"""
Case 3 - Advanced:
We open the file in read mode and go through it one line at a time.
For every line we add one to line_count.
split() breaks the line into words, and len() counts them.
Adding those counts gives the total number of words.
"""

with tempfile.TemporaryDirectory() as tmp:
    file_path = Path(tmp) / "config.txt"
    file_path.write_text("theme=light\nlanguage=en\n", encoding="utf-8")
    lines = file_path.read_text(encoding="utf-8").splitlines()
    updated = []
    for line in lines:
        if line.startswith("theme="):
            updated.append("theme=dark")
        else:
            updated.append(line)
    temp_path = file_path.with_suffix(".tmp")
    temp_path.write_text("\n".join(updated) + "\n", encoding="utf-8")
    temp_path.replace(file_path)
    print(file_path.read_text(encoding="utf-8"))

"""
Case 4 - Extra:
We read the config file and split it into separate lines.
The loop changes only the line that starts with theme=.
We write the new text to a temporary file first.
replace() swaps it into place, which lowers the risk of a half-written file.
"""

with tempfile.TemporaryDirectory() as tmp:
    log_path = Path(tmp) / "service.log"
    backup_path = Path(tmp) / "service.log.bak"
    with open(log_path, "a", encoding="utf-8") as file:
        for i in range(1, 4):
            file.write("event " + str(i) + "\n")
    if log_path.exists():
        log_path.replace(backup_path)
    with open(log_path, "w", encoding="utf-8") as file:
        file.write("new log started\n")
    print("Backup exists:", backup_path.exists())
    print("Current log:")
    print(log_path.read_text(encoding="utf-8"))

"""
Case 5 - Industrial:
This is a simple log rotation pattern used by small services.
We append a few events, then move the old log to a backup name.
A fresh log file is opened with mode w so it starts empty.
Checking exists() proves that the backup was created safely.
"""
