try:
    import requests
except ImportError:
    requests = None

if requests is None:
    print("requests is not installed")
else:
    try:
        response = requests.get("https://jsonplaceholder.typicode.com/todos/1", timeout=3)
        print("Status:", response.status_code)
        print("Data:", response.json())
    except requests.RequestException as error:
        print("Network error:", error)

"""
Case 1 - Easy:
We import requests safely so the file still runs if it is missing.
get() sends an HTTP GET request to the address.
status_code tells us whether the request worked.
json() turns the response body into a Python dictionary.
"""

if requests is None:
    print("requests is not installed")
else:
    try:
        params = {"userId": 1}
        headers = {"Accept": "application/json"}
        response = requests.get("https://jsonplaceholder.typicode.com/todos", params=params, headers=headers, timeout=3)
        data = response.json()
        print("Items:", len(data))
        print("First title:", data[0]["title"])
    except requests.RequestException as error:
        print("Network error:", error)

"""
Case 2 - Medium:
Query parameters are passed with the params dictionary.
requests adds them to the URL for us.
headers send extra information such as the expected response type.
The JSON list is then read like a normal Python list.
"""

if requests is None:
    print("requests is not installed")
else:
    try:
        payload = {"title": "Learn requests", "body": "Practice API calls", "userId": 1}
        response = requests.post("https://jsonplaceholder.typicode.com/posts", json=payload, timeout=3)
        print("Status:", response.status_code)
        print("Created:", response.json())
    except requests.RequestException as error:
        print("Network error:", error)

"""
Case 3 - Extra:
post() sends data to the server instead of only asking for data.
json=payload converts the dictionary to JSON and sets the right header.
The response usually contains the created object with an id.
Network problems are caught so the program does not crash.
"""

if requests is None:
    print("requests is not installed")
else:
    try:
        response = requests.get("https://jsonplaceholder.typicode.com/todos/999999", timeout=3)
        response.raise_for_status()
    except requests.HTTPError as error:
        print("HTTP error:", error)
    except requests.RequestException as error:
        print("Network error:", error)

"""
Case 4 - Advanced:
raise_for_status() turns a bad HTTP status into an exception.
A 404 response means the requested item was not found.
HTTPError is caught separately from connection problems.
This keeps error messages clear for the caller.
"""

if requests is None:
    print("requests is not installed")
else:
    session = requests.Session()
    session.headers.update({"User-Agent": "LearningClient/1.0"})
    request = requests.Request("GET", "https://jsonplaceholder.typicode.com/users/1")
    prepared = session.prepare_request(request)
    print("Method:", prepared.method)
    print("URL:", prepared.url)
    print("Headers:", dict(prepared.headers))

"""
Case 5 - Industrial:
A Session keeps shared settings such as headers between calls.
Request describes one HTTP call without sending it yet.
prepare_request() merges the session settings into the request.
This is useful for building API clients with consistent defaults.
"""
