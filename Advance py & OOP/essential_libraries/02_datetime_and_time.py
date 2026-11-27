import time
from datetime import date, datetime, timedelta, timezone

now = datetime.now()
print("Now:", now)
print("Date:", now.date())
print("Time:", now.time().strftime("%H:%M:%S"))

"""
Case 1 - Easy:
datetime.now() gives the current local date and time.
date() keeps only the calendar date.
time() keeps only the clock time.
strftime() formats the time with hours, minutes, and seconds.
"""

text = "2026-11-28 14:30"
parsed = datetime.strptime(text, "%Y-%m-%d %H:%M")
print("Parsed:", parsed)
print("Readable:", parsed.strftime("%d %B %Y, %I:%M %p"))

"""
Case 2 - Medium:
strptime() turns text into a datetime object.
The format string explains where the year, month, day, hour, and minute sit.
Once parsed, the value can be used for date maths.
strftime() then writes it in a friendlier style.
"""

birth = date(2000, 5, 14)
today = date(2026, 11, 28)
age = today.year - birth.year
if (today.month, today.day) < (birth.month, birth.day):
    age -= 1
print("Age:", age)
next_week = today + timedelta(days=7)
print("Next week:", next_week)

"""
Case 3 - Advanced:
We subtract years first to get a rough age.
If this year's birthday has not happened yet, we subtract one more.
timedelta represents a length of time such as seven days.
Adding it to a date gives a new date.
"""

utc_now = datetime.now(timezone.utc)
india = utc_now.astimezone(timezone(timedelta(hours=5, minutes=30)))
print("UTC:", utc_now.strftime("%Y-%m-%d %H:%M"))
print("India:", india.strftime("%Y-%m-%d %H:%M"))

"""
Case 4 - Extra:
timezone.utc marks a datetime as UTC, which is a safe shared time zone.
astimezone() converts the same moment into another time zone.
India is five hours and thirty minutes ahead of UTC.
Keeping UTC internally and converting for display avoids confusion.
"""

def write_log(message):
    stamp = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    return stamp + " " + message

start = time.perf_counter()
print(write_log("job started"))
time.sleep(0.01)
print(write_log("job finished"))
print("Elapsed:", round(time.perf_counter() - start, 4), "seconds")

"""
Case 5 - Industrial:
Log lines usually start with a UTC timestamp.
The function formats the time in a standard machine-friendly shape.
perf_counter() measures short durations with high precision.
The difference between the two readings is the elapsed time.
"""
