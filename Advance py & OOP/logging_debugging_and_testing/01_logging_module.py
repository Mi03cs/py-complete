import io
import json
import logging
import tempfile
from logging.handlers import RotatingFileHandler
from pathlib import Path

logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s", force=True)
logging.info("Application started")
logging.warning("Disk space is low")
logging.error("Payment failed")

"""
Case 1 - Easy:
basicConfig sets the level and the shape of each log line.
INFO, WARNING, and ERROR are severity levels.
Only messages at or above the chosen level are shown.
This is better than print because logs can be filtered later.
"""

logging.basicConfig(level=logging.DEBUG, format="%(name)s - %(levelname)s - %(message)s", force=True)
orders = logging.getLogger("orders")
payments = logging.getLogger("payments")
orders.debug("Order 1 created")
payments.info("Payment 1 captured")
print("Order logger level:", orders.level)

"""
Case 2 - Medium:
getLogger creates a named logger for one part of the app.
Child loggers carry their name into every message.
Filtering by logger name is easy in large systems.
DEBUG is the lowest level, so it shows the most detail.
"""

stream = io.StringIO()
logger = logging.getLogger("reports")
logger.setLevel(logging.INFO)
handler = logging.StreamHandler(stream)
handler.setFormatter(logging.Formatter("%(levelname)s | %(message)s"))
logger.handlers = [handler]
logger.propagate = False
logger.info("Report ready")
print("Captured:", stream.getvalue().strip())

"""
Case 3 - Advanced:
A handler decides where a log message goes.
A formatter decides how the message looks.
The StringIO handler keeps the output in memory for this example.
propagate=False stops the message from also going to the root logger.
"""

with tempfile.TemporaryDirectory() as tmp:
    path = Path(tmp) / "service.log"
    handler = RotatingFileHandler(path, maxBytes=200, backupCount=1)
    handler.setFormatter(logging.Formatter("%(asctime)s %(message)s"))
    logger = logging.getLogger("rotating")
    logger.setLevel(logging.INFO)
    logger.handlers = [handler]
    logger.propagate = False
    for i in range(10):
        logger.info("event %d", i)
    handler.close()
    print("Files:", sorted(item.name for item in Path(tmp).iterdir()))

"""
Case 4 - Extra:
RotatingFileHandler writes logs to a file and limits its size.
When the file grows past maxBytes, it starts a backup file.
backupCount controls how many old files are kept.
This keeps long-running services from filling the disk.
"""

class JsonFormatter(logging.Formatter):
    def format(self, record):
        payload = {
            "level": record.levelname,
            "logger": record.name,
            "message": record.getMessage()
        }
        return json.dumps(payload)

stream = io.StringIO()
handler = logging.StreamHandler(stream)
handler.setFormatter(JsonFormatter())
logger = logging.getLogger("audit")
logger.setLevel(logging.INFO)
logger.handlers = [handler]
logger.propagate = False
logger.info("user %s logged in", "ali")
print("Structured log:", stream.getvalue().strip())

"""
Case 5 - Industrial:
Structured logs are JSON lines that log tools can read easily.
The custom formatter builds a dictionary and dumps it as JSON.
record.getMessage() fills in the placeholders safely.
This makes searching and alerting much simpler in production.
"""
