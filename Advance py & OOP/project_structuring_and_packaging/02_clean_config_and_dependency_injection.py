import os
from dataclasses import dataclass
from typing import Protocol

@dataclass
class Config:
    host: str = "localhost"
    port: int = 8000

config = Config()
print("Config:", config)
print("Host:", config.host)
print("Port:", config.port)

"""
Case 1 - Easy:
A dataclass is a clean way to hold settings.
Defaults keep simple runs short and readable.
Changing one line in code changes the value for every new config.
Keeping settings together is easier than using loose global variables.
"""

old_mode = os.environ.get("APP_MODE")
os.environ["APP_MODE"] = "testing"
mode = os.environ.get("APP_MODE", "development")
print("Mode:", mode)
if old_mode is None:
    os.environ.pop("APP_MODE", None)
else:
    os.environ["APP_MODE"] = old_mode
print("Restored:", os.environ.get("APP_MODE"))

"""
Case 2 - Medium:
Environment variables are a common way to set values outside code.
get() falls back to development when the variable is missing.
The old value is restored so the example does not affect later work.
This keeps local, test, and production settings separate.
"""

@dataclass
class ServiceConfig:
    host: str = "localhost"
    port: int = 8000
    debug: bool = False

    @classmethod
    def from_env(cls):
        return cls(
            host=os.environ.get("SERVICE_HOST", "localhost"),
            port=int(os.environ.get("SERVICE_PORT", "8000")),
            debug=os.environ.get("SERVICE_DEBUG", "0") == "1"
        )

old_host = os.environ.get("SERVICE_HOST")
old_port = os.environ.get("SERVICE_PORT")
old_debug = os.environ.get("SERVICE_DEBUG")
os.environ["SERVICE_HOST"] = "127.0.0.1"
os.environ["SERVICE_PORT"] = "9000"
os.environ["SERVICE_DEBUG"] = "1"
config = ServiceConfig.from_env()
print("Config:", config)
for name, old in [("SERVICE_HOST", old_host), ("SERVICE_PORT", old_port), ("SERVICE_DEBUG", old_debug)]:
    if old is None:
        os.environ.pop(name, None)
    else:
        os.environ[name] = old

"""
Case 3 - Advanced:
from_env() gathers settings in one place.
Text from the environment is changed into int and bool values.
The classmethod always creates the right ServiceConfig object.
Central parsing avoids scattered checks across the app.
"""

class EmailSender:
    def send(self, message):
        return "Email: " + message

class SmsSender:
    def send(self, message):
        return "SMS: " + message

class Notifier:
    def __init__(self, sender):
        self.sender = sender

    def alert(self, text):
        return self.sender.send(text)

sms_notifier = Notifier(SmsSender())
email_notifier = Notifier(EmailSender())
print(sms_notifier.alert("Order paid"))
print(email_notifier.alert("Order paid"))

"""
Case 4 - Extra:
Dependency injection means giving an object the helper it needs.
Notifier does not create EmailSender or SmsSender itself.
Changing the sender changes behaviour without editing Notifier.
This makes code easier to test and easier to reuse.
"""

@dataclass
class AppConfig:
    app_name: str
    debug: bool = False

class Sender(Protocol):
    def send(self, message):
        raise NotImplementedError

class EmailSender:
    def send(self, message):
        return "email sent: " + message

class LogSender:
    def send(self, message):
        return "logged instead: " + message

def build_sender(debug):
    if debug:
        return LogSender()
    return EmailSender()

class App:
    def __init__(self, config, sender):
        self.config = config
        self.sender = sender

    def run(self):
        return self.config.app_name + " -> " + self.sender.send("started")

config = AppConfig("ShopApi", debug=True)
app = App(config, build_sender(config.debug))
print("Result:", app.run())
print("Debug mode?", config.debug)

"""
Case 5 - Industrial:
A Protocol describes the send method a helper must provide.
build_sender picks the real helper from the config.
App receives both config and sender, so it has no hidden setup.
In production this keeps wiring in one place and testing simple.
"""
