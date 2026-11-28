<div align="center">

<img src="./assets/banner.jpg" alt="py-complete Banner" width="100%" />

# Python Learning Workspace

Notes, practice problems, advanced Python examples, office and speech scripts, and Windows tools in one place.

🌐 **Explore the Live Interactive 3D Website:** [https://mi03cs.github.io/py-complete/](https://mi03cs.github.io/py-complete/)

⭐ *If you find these notes, practice problems, or `.exe` tools helpful, please consider giving this repository a Star before cloning! It takes one click and helps others discover this project.*

<p>
  <a href="https://mi03cs.github.io/py-complete/"><img src="https://img.shields.io/badge/Live-Interactive%20Website-00f5d4?style=for-the-badge" alt="Live Interactive Website" /></a>
  <a href="https://github.com/Mi03cs/py-complete/releases"><img src="https://img.shields.io/badge/Windows-.exe%20Releases-38bdf8?style=for-the-badge" alt="Windows .exe Releases" /></a>
  <a href="./Python%20ChapterWise%20Notes"><img src="https://img.shields.io/badge/Stage%201-Chapterwise%20Notes-7b2cbf?style=for-the-badge" alt="Stage 1 Notes" /></a>
  <a href="./Advance%20py%20%26%20OOP"><img src="https://img.shields.io/badge/Stage%203-OOP%20%26%20Advanced-00f5d4?style=for-the-badge" alt="Stage 3 OOP and Advanced" /></a>
  <a href="./imp%20code"><img src="https://img.shields.io/badge/Utility-Scripts-38bdf8?style=for-the-badge" alt="Utility Scripts" /></a>
</p>

</div>


This folder is a hands-on Python workspace. It keeps notes, practice problems, mini projects, advanced examples, office and speech scripts, and a few Windows tools in one place. It is useful if you want to start with the basics and then move into data work and automation at your own pace.

Most of the material is self-contained. A few scripts use fixed Windows paths or outside tools, so check those notes before you run them.

## Folder Structure

```text
Py Tutroial/
├── AI RM.pdf                         # AI learning roadmap, separate from the Python lessons
├── Advance py & OOP/                 # 57 scripts on intermediate and advanced Python
│   ├── advanced_oop/                 # dataclasses, class/static methods, properties, ABC, MRO
│   ├── async_and_concurrency/        # asyncio, threads, processes, GIL notes
│   ├── databases_and_apis/           # sqlite3, CRUD, ORM ideas, FastAPI patterns
│   ├── essential_libraries/          # os, pathlib, datetime, random, re, requests, pandas
│   ├── file_and_exception_handling/  # text, JSON, CSV, try/except, custom errors
│   ├── functions_and_functional/     # arguments, scope, lambda, map/filter/zip
│   ├── intermediate_python_shortcuts/# comprehensions, decorators, generators
│   ├── logging_debugging_and_testing/# logging, unittest, debugging tools
│   ├── oop_complete/                 # classes, inheritance, composition, dunder methods
│   ├── project_structuring_and_packaging/ # modules, packages, config, dependency injection
│   ├── python_internals_and_memory/  # context managers, iterators, copies, garbage collection
│   ├── sets/                         # unique values, set operations, conversions
│   └── type_hinting_and_validation/  # typing module and pydantic
├── Data-Cleaning-with-Python-and-Pandas/
│   ├── Data Cleaning with Python and Pandas.ipynb
│   ├── README.md                     # long write-up that matches the notebook
│   └── .git/                         # Git data from the source project
├── EXE/                              # 7 Windows executables built from Python scripts (Available in GitHub Releases)
│   ├── Code Extractor-pxt.exe
│   ├── Code-Extractor-txt.exe
│   ├── Structure Maker.exe
│   ├── TreeExtractor.exe
│   ├── mp3-merge.exe
│   ├── mp4-to-mp3.exe
│   └── video-to mp3.exe
├── Learn/                            # office files, PDF, speech, and Windows demos
│   ├── Comparison.md                 # Whisper vs Vosk and pyttsx3 vs Edge TTS
│   ├── DOCX.py                       # module inspector that writes a Word report
│   ├── Edge-tts.py                   # online neural TTS comparison
│   ├── Learn.txt                     # informal library checklist
│   ├── PPTX.py                       # PowerPoint demo with text, table, chart
│   ├── Pyttsx3.py                    # offline TTS demo
│   ├── Pywin32.py                    # Windows API demo menu
│   ├── XLS.py                        # Excel demo with formulas and chart
│   ├── learn.md                      # empty note file
│   ├── report-lab-pdf.py             # ReportLab PDF demo
│   ├── speech_recognition.py         # microphone and audio-file STT menu
│   ├── test.py                       # tiny pyttsx3 check
│   ├── vosk-stt.py                   # offline STT with a Vosk model
│   └── whisper-stt.py                # offline STT with Whisper
├── Phases - 1 AIRM/                  # hidden folder with an AI roadmap starter
│   └── Mini-Projects/
│       ├── CalculatorScript.py
│       └── To-Do List.py             # empty file
├── PY-100s/                          # 100 numbered exercises plus 2 extras
│   ├── basic_io_arithmetic/          # q01-q20
│   ├── conditionals_and_loops/       # q21-q40
│   ├── strings/                      # q41-q60
│   ├── lists/                        # q61-q80
│   ├── tuples/                       # q81-q90
│   ├── dictionaries/                 # q91-q100
│   ├── Print table using loop.py
│   ├── Py module ttsx3.py
│   ├── programming_exercises.pdf     # the exercise list
│   └── tuple_50_functions.pdf        # tuple methods and operations cheat sheet
├── Python ChapterWise Notes/         # scanned notes, practice sets, and projects
│   ├── Chapter 0/ ... Chapter 13/    # one PDF per lesson and usually one practice PDF
│   ├── Project 1/                    # Snake Water Gun, with PDF and main.py
│   ├── Project 2/                    # number guessing game, with PDF, main.py, hiscore.txt
│   ├── Project 3/                    # library console app, with PDF, main.py, index.html
│   ├── Project-1.py                  # another Snake Water Gun version
│   ├── Project_2.py                  # another guessing game version
│   └── The Ultimate Python Handbook.pdf
├── Video-to-mp3 py/                  # ffmpeg wrappers for audio work
│   ├── mp3-merge.py
│   ├── mp4-to-mp3.py
│   └── video-to mp3.py
└── imp code/                         # standalone GUI and command-line tools
    ├── Code Extractor-pxt.py
    ├── Code-Extractor-txt.py
    ├── Fast_Api_Checker.py
    ├── Multiple_File-Code_Extractor.py
    ├── Structure Analyzer.py
    ├── Structure Maker.py
    ├── Tokenizer.md
    ├── jpg to pdf converter.py
    ├── ppsc_img_maker.py
    ├── structure reader.py
    └── worm.py
```

## Learning Roadmap

<details>
<summary><b>Stage 1: Python Fundamentals and Notes</b></summary>

Start in `Python ChapterWise Notes/`. The PDFs are scanned notes from a CodeWithHarry-style course. Most chapters have a lesson PDF and a practice-set PDF. Chapters 0 to 9 cover the early material. Chapters 10 to 13 move into classes, file handling, exceptions, type hints, and other advanced bits.

The folder also has small scripts you can run as you go:

- `Chapter 11/` scripts use inheritance, properties, operator overloading, and vectors.
- `Chapter 12/` scripts cover file reading, lists, division errors, and writing a table to `mytable.txt`.
- `Chapter 13/` has formatting practice. One practice file is empty.
- `Project 1/main.py` and `Project-1.py` are Snake Water Gun games.
- `Project 2/main.py` and `Project_2.py` are guessing games. The first one keeps a high score in `hiscore.txt`.
- `Project 3/main.py` is a small library menu app for listing, borrowing, and returning books.

After that, skim `The Ultimate Python Handbook.pdf` as a reference. The root `AI RM.pdf` is a separate eight-phase AI roadmap. The hidden `Phases - 1 AIRM/` folder has a calculator script and an empty To-Do List file.

</details>

<details>
<summary><b>Stage 2: Core Logic and Problem Solving</b></summary>

Move to `PY-100s/`. It has 100 numbered scripts, named `q01` to `q100`, split into six folders:

| Folder | Question range | Main focus |
| --- | --- | --- |
| `basic_io_arithmetic/` | 1-20 | input, calculations, conversions, area and interest |
| `conditionals_and_loops/` | 21-40 | checks, factoring, prime numbers, Fibonacci, digit work |
| `strings/` | 41-60 | case, vowel counts, reversal, split, replace, frequency |
| `lists/` | 61-80 | search, sort, duplicates, union, slicing, rotation |
| `tuples/` | 81-90 | tuple basics, conversion, indexing, sums |
| `dictionaries/` | 91-100 | keys, values, updates, merging, sorting |

Each script is short. Most end with a plain-language comment block that explains what the code does. `programming_exercises.pdf` is the question list. `tuple_50_functions.pdf` is a quick tuple reference. Two extra scripts show a multiplication table and a simple `pyttsx3` speaker.

</details>

<details>
<summary><b>Stage 3: Intermediate and Advanced Python</b></summary>

Work through `Advance py & OOP/` next. It contains 57 runnable scripts in 13 topic folders. Each file is a small lesson with comments.

| Folder | What you will see |
| --- | --- |
| `functions_and_functional/` | parameters, defaults, `*args`, `**kwargs`, scope, lambda, `map`, `filter`, `zip` |
| `intermediate_python_shortcuts/` | list and dict comprehensions, decorators, generators with `yield` |
| `oop_complete/` | classes, `self`, class variables, inheritance, method overriding, composition, encapsulation, polymorphism, magic methods |
| `advanced_oop/` | dataclasses, class and static methods, `@property`, abstract base classes, method resolution order |
| `sets/` | unique values, union, intersection, difference, type conversion |
| `file_and_exception_handling/` | text files, JSON, CSV, `try`/`except`/`else`/`finally`, custom errors |
| `essential_libraries/` | `os`, `pathlib`, `datetime`, `random`, `math`, `re`, `requests`, pandas, NumPy, dotenv |
| `type_hinting_and_validation/` | type hints, `typing`, pydantic validation |
| `logging_debugging_and_testing/` | logging, rotating files, `unittest`, mocks, tracebacks, warnings |
| `project_structuring_and_packaging/` | modules, packages, `__init__.py`, config, dependency injection |
| `python_internals_and_memory/` | context managers, custom iterators, shallow vs deep copy, reference counts and garbage collection |
| `async_and_concurrency/` | `asyncio`, threads, processes, thread pools, GIL notes |
| `databases_and_apis/` | in-memory SQLite, CRUD, transactions, ORM-style data classes, FastAPI routers and dependency injection |

The scripts use temporary folders or in-memory databases, so most of them do not leave files behind.

</details>

<details>
<summary><b>Stage 4: Data Analysis and Automation</b></summary>

Open `Data-Cleaning-with-Python-and-Pandas/` after you are comfortable with lists, dictionaries, and functions. The notebook walks through a messy 10-row dataset. It covers tidy data rules, EDA, box plots, histograms, bad numeric values, outliers, missing values, `assert` checks, and reshaping with `pandas.melt()`. The `README.md` in that folder is a longer written version of the same lesson.

One thing to fix before running all cells: the notebook reads `C:/cleaning_data/friends.txt`. That file is not in this workspace. Put the data there or change the path in the notebook. The folder also has its own `.git` data because it was copied from a separate project.

Then explore `Learn/`:

| File | What it does |
| --- | --- |
| `DOCX.py` | Inspects a Python module, prints a Rich table, and writes a Word report |
| `XLS.py` | Builds an Excel sales sheet with formulas, styling, and a bar chart |
| `PPTX.py` | Builds slides with a title, text box, table, and chart |
| `report-lab-pdf.py` | Writes a PDF with text, a table, a chart, and a Unicode example |
| `speech_recognition.py` | Menu for microphone and file input, Google, PocketSphinx, Whisper, background listening |
| `whisper-stt.py` | Records audio and transcribes it with a local Whisper model |
| `vosk-stt.py` | Records or reads WAV files and transcribes them with a local Vosk model |
| `Pyttsx3.py` | Shows offline voices, rate, volume, file output, and stop/start behavior |
| `Edge-tts.py` | Compares a normal neural voice with a Turbo multilingual voice |
| `Pywin32.py` | Menu covering 11 Windows API areas, including clipboard, windows, services, and COM |
| `test.py` | Tiny check that prints the `pyttsx3` module contents |

`Comparison.md` explains when to pick Whisper or Vosk, and when to pick pyttsx3 or Edge TTS. `Learn.txt` is a checklist of libraries the author tried. `learn.md` is currently empty.

</details>

<details>
<summary><b>Stage 5: Practical Utilities and Windows Executables</b></summary>

The last stage is the useful stuff. `imp code/` has the source scripts. `Video-to-mp3 py/` has the audio scripts. `EXE/` has Windows builds of six of those tools, plus one tree tool whose source is not in this folder. See the next section for the file-by-file list.

Some scripts have hard-coded paths such as `E:\Videos` and `E:\pdf piicd certificate`. Open the `.py` file and change those paths for your machine.

</details>

## Tools & Utility Scripts

<details>
<summary><b>Standalone Python tools</b></summary>

| Script | What it does |
| --- | --- |
| `imp code/Code Extractor-pxt.py` | Tkinter backup tool. Packs a whole folder into one text file and can rebuild the folder. Binary files are stored as Base64. The file name is a bit confusing; this one writes a `.txt` backup. |
| `imp code/Code-Extractor-txt.py` | Tkinter tool that packs a folder into a JSON-based `.pxt` archive and unpacks it again. This is the one that uses `.pxt`. |
| `imp code/Multiple_File-Code_Extractor.py` | Dumps every file in a folder into one text file with clear file headers. Binary files are skipped by default. |
| `imp code/Structure Analyzer.py` | Writes an indented folder tree and the text inside each file to `structure_analysis.txt`. |
| `imp code/Structure Maker.py` | PyQt6 tool that reads a pasted tree, such as `project/ ├── src/ ...`, and creates those folders and files. |
| `imp code/structure reader.py` | Tkinter version of the tree creator. It opens with a sample structure already in the input box. |
| `imp code/Fast_Api_Checker.py` | Terminal chat using the Groq API. It lists models and keeps chat history. Replace the `api-key-hereexo` placeholder with your own key before use. |
| `imp code/jpg to pdf converter.py` | Converts JPG and JPEG files into separate PDFs inside a `pdf` subfolder. The input folder is fixed in the script. |
| `imp code/ppsc_img_maker.py` | Tkinter passport photo resizer. Crops to 3.5 cm x 4.5 cm at 300 DPI and lowers quality until the JPG is under 60 KB. |
| `imp code/worm.py` | Chat demo using a WormGPT model from Hugging Face. It needs heavy ML libraries and model access. |
| `imp code/Tokenizer.md` | A prompt note about tracking token use in chat sessions. It is not a script. |
| `Video-to-mp3 py/video-to mp3.py` | Uses ffmpeg to convert videos in `E:\Videos` to MP3 files in an `Audio` subfolder. |
| `Video-to-mp3 py/mp4-to-mp3.py` | Similar converter with explicit MP3 bitrate and sample rate settings. |
| `Video-to-mp3 py/mp3-merge.py` | Uses ffmpeg concat to merge all MP3 files in `E:\Videos\Audio` into `merged_audio.mp3`. |

The audio scripts need `ffmpeg` installed and available on `PATH`.

</details>

<details>
<summary><b>Windows .exe tools</b></summary>

These are Windows builds made with PyInstaller. They do not need Python installed to run.

| Executable | What it does | Source `.py` file |
| --- | --- | --- |
| `Code Extractor-pxt.exe` | Text backup and rebuild GUI for whole folders | `imp code/Code Extractor-pxt.py` |
| `Code-Extractor-txt.exe` | `.pxt` archive and rebuild GUI | `imp code/Code-Extractor-txt.py` |
| `Structure Maker.exe` | Creates folders and files from a pasted tree, using PyQt6 | `imp code/Structure Maker.py` |
| `TreeExtractor.exe` | Reads a folder, shows its tree, and exports it as TXT or HTML | No `.py` file in this workspace. The build came from `Tree Extractor.py`. |
| `mp3-merge.exe` | Merges MP3 files into one track | `Video-to-mp3 py/mp3-merge.py` |
| `mp4-to-mp3.exe` | Converts video files to MP3 with set audio settings | `Video-to-mp3 py/mp4-to-mp3.py` |
| `video-to mp3.exe` | Converts video files to MP3 using ffmpeg's audio mapping | `Video-to-mp3 py/video-to mp3.py` |

The three audio executables still need `ffmpeg` on your system. They also use the hard-coded `E:\Videos` folder, so edit and rebuild the Python source if your files live somewhere else.

</details>

<details>
<summary><b>Windows Executables (.exe) via GitHub Releases</b></summary>

The `.exe` binaries are kept out of the main repository tree to keep the repo lightweight. This applies to `Structure Maker.exe`, `TreeExtractor.exe`, `Code Extractor-pxt.exe`, `Code-Extractor-txt.exe`, `mp3-merge.exe`, `mp4-to-mp3.exe`, and `video-to mp3.exe`. The `.py` source code for these tools is kept in `imp code/` and `Video-to-mp3 py/`.

Windows users can get the ready-to-run files from the **Releases** tab on the right side of the GitHub repository page. Open **Releases**, choose the latest release, and download the `.exe` file you need. You do not need Python installed to run it.

</details>

## How to Get Started

1. Open a terminal in the root folder:

```powershell
cd "E:\Py Tutroial"
```

If you copied the folder somewhere else, use that path instead.

2. Make a virtual environment:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, run this first:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

3. Install only the libraries you need. There is no single `requirements.txt` file in the root folder. For a general setup, start with:

```powershell
pip install pandas numpy matplotlib openpyxl python-pptx python-docx reportlab pillow pyttsx3 edge-tts rich
```

For the advanced folder, also install what a script asks for. Common extras are `requests`, `python-dotenv`, `fastapi`, `pydantic`, and `pytest`.

For speech work, add the tools for the script you want to run:

```powershell
pip install SpeechRecognition pyaudio sounddevice soundfile openai-whisper vosk
```

`whisper-stt.py` and `vosk-stt.py` also need local model folders. Check the paths at the top of each file.

4. Run a Python script from the root folder:

```powershell
python "PY-100s\basic_io_arithmetic\q01_sum_of_two_numbers.py"
python "Python ChapterWise Notes\Project 1\main.py"
```

The quotes matter because many folder names contain spaces.

5. Open the notebook:

```powershell
pip install notebook
jupyter notebook
```

Then open `Data-Cleaning-with-Python-and-Pandas/Data Cleaning with Python and Pandas.ipynb`. Update the `data = "C:/cleaning_data/friends.txt"` line before running all cells.

6. Use the executables:

Double-click a file in `EXE/` on Windows. The GUI tools ask you to pick folders or files. The audio tools run in a terminal and expect the paths written in their source code. To change that behavior, edit the matching `.py` file and rebuild with PyInstaller.

## Prerequisites

| Item | Needed for |
| --- | --- |
| Python 3.10 or newer | All `.py` scripts. The workspace was checked with Python 3.10. |
| Basic Python knowledge | Chapters, PY-100s, and most advanced scripts |
| `numpy`, `pandas`, `matplotlib` | Data-cleaning notebook and pandas examples |
| `openpyxl`, `python-pptx`, `python-docx`, `reportlab`, `Pillow` | Excel, PowerPoint, Word, PDF, JPG tools |
| `pyttsx3`, `edge-tts` | Offline and online text-to-speech |
| `SpeechRecognition`, `pyaudio`, `sounddevice`, `soundfile` | Microphone and WAV input |
| `openai-whisper`, `vosk` | Local speech-to-text |
| `requests`, `python-dotenv`, `fastapi`, `pydantic` | API calls, environment files, FastAPI examples |
| `tkinter` | Most GUI tools in `imp code/`. It ships with standard Python on Windows. |
| `PyQt6` | `imp code/Structure Maker.py` and `Structure Maker.exe` source |
| `pyinstaller` | Rebuilding the `.exe` files |
| `ffmpeg` | All MP3 merge and video-to-MP3 scripts and executables |
| `torch`, `transformers`, `datasets` | Only `imp code/worm.py` |

Some demos can change files, open message boxes, start Notepad, or call online APIs. Read the script before running it if you are unsure what it does.
