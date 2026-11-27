import os
import tempfile
from pathlib import Path
try:
    from dotenv import load_dotenv
except ImportError:
    load_dotenv = None

mode = os.getenv("LEARN_APP_MODE", "development")
print("Mode:", mode)
print("Missing value:", os.getenv("LEARN_NOT_SET_KEY", "fallback"))

"""
Case 1 - Easy:
os.getenv() reads an environment variable by name.
The second argument is used when the variable is missing.
This lets a program start with safe defaults.
Secrets and machine-specific settings should come from the environment.
"""

if load_dotenv is None:
    print("python-dotenv is not installed")
else:
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / ".env"
        path.write_text("LEARN_APP_NAME=ShopEasy\nLEARN_APP_PORT=8000\n", encoding="utf-8")
        load_dotenv(dotenv_path=path)
        print("Name:", os.getenv("LEARN_APP_NAME"))
        print("Port:", os.getenv("LEARN_APP_PORT"))
        os.environ.pop("LEARN_APP_NAME", None)
        os.environ.pop("LEARN_APP_PORT", None)

"""
Case 2 - Medium:
We create a temporary .env file with two settings.
load_dotenv() reads the file and puts the values into os.environ.
os.getenv() then reads them like normal environment variables.
We remove the test keys at the end so they do not affect other code.
"""

if load_dotenv is None:
    print("python-dotenv is not installed")
else:
    os.environ["LEARN_MODE"] = "production"
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / ".env"
        path.write_text("LEARN_MODE=testing\n", encoding="utf-8")
        load_dotenv(dotenv_path=path, override=False)
        print("Without override:", os.getenv("LEARN_MODE"))
        load_dotenv(dotenv_path=path, override=True)
        print("With override:", os.getenv("LEARN_MODE"))
    os.environ.pop("LEARN_MODE", None)

"""
Case 3 - Advanced:
The environment already has LEARN_MODE set to production.
With override=False, load_dotenv keeps the existing value.
With override=True, the .env file is allowed to replace it.
Knowing this difference prevents surprise changes in production.
"""

if load_dotenv is None:
    print("python-dotenv is not installed")
else:
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / ".env"
        path.write_text("LEARN_DB_HOST=localhost\nLEARN_DB_USER=admin\n", encoding="utf-8")
        load_dotenv(dotenv_path=path)
        required = ["LEARN_DB_HOST", "LEARN_DB_USER", "LEARN_DB_PASSWORD"]
        missing = []
        for key in required:
            if not os.getenv(key):
                missing.append(key)
        print("Missing settings:", missing)
        os.environ.pop("LEARN_DB_HOST", None)
        os.environ.pop("LEARN_DB_USER", None)

"""
Case 4 - Extra:
Apps often need a few required settings before they can start.
We load the .env file and then check each required key.
Missing keys are collected in a list instead of crashing one by one.
The caller can show that list and stop with a clear message.
"""

class AppConfig:
    def __init__(self):
        self.name = os.getenv("LEARN_APP_NAME", "ShopEasy")
        self.mode = os.getenv("LEARN_APP_MODE", "development")
        self.debug = os.getenv("LEARN_APP_DEBUG", "false").lower() == "true"

    def show(self):
        return {"name": self.name, "mode": self.mode, "debug": self.debug}

config = AppConfig()
print(config.show())
print("Secret example:", "***" if os.getenv("LEARN_API_KEY") else "not set")

"""
Case 5 - Industrial:
AppConfig gathers environment settings in one place.
Each setting has a safe default for local development.
The debug text is converted to a real True or False value.
Secrets are never printed, only checked for presence.
"""
