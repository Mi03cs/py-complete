import copy

original = [[1, 2], [3, 4]]
shallow = copy.copy(original)
shallow[0].append(99)
print("Original:", original)
print("Shallow:", shallow)
print("Outer same object?", original is shallow)
print("Inner same object?", original[0] is shallow[0])

"""
Case 1 - Easy:
copy.copy() builds a new outer list.
The inner lists are still shared with the original.
Changing shallow[0] also changes original[0].
That is why this is called a shallow copy.
"""

original = [[1, 2], [3, 4]]
deep = copy.deepcopy(original)
deep[0].append(99)
print("Original:", original)
print("Deep:", deep)
print("Inner same object?", original[0] is deep[0])

"""
Case 2 - Medium:
deepcopy() copies the outer list and every nested object.
The inner lists are different objects now.
Changing the copy leaves the original untouched.
Use deepcopy when nested data must be independent.
"""

class Settings:
    def __init__(self, name, options):
        self.name = name
        self.options = options

settings = Settings("shop", {"theme": "light"})
shallow = copy.copy(settings)
deep = copy.deepcopy(settings)
shallow.options["theme"] = "dark"
print("Original options:", settings.options)
print("Shallow options:", shallow.options)
print("Deep options:", deep.options)

"""
Case 3 - Advanced:
Shallow copy makes a new Settings object but shares the options dictionary.
Deepcopy also duplicates the dictionary.
The original changes through the shallow copy but not through the deep copy.
Mutable fields are the main reason to choose between them.
"""

users = {
    "ali": {"scores": [10, 20]},
    "sara": {"scores": [30, 40]}
}
backup = copy.deepcopy(users)
users["ali"]["scores"].append(50)
print("Live:", users["ali"]["scores"])
print("Backup:", backup["ali"]["scores"])
print("Top-level keys same object?", users.keys() == backup.keys())

"""
Case 4 - Extra:
This case protects a backup of user data from later changes.
deepcopy duplicates each nested score list.
The live data gains 50 while the backup stays unchanged.
Comparing keys shows both dictionaries have the same labels, not shared data.
"""

DEFAULT_CONFIG = {
    "database": {"host": "localhost", "port": 5432},
    "features": {"email": True}
}

def build_config(overrides=None):
    config = copy.deepcopy(DEFAULT_CONFIG)
    if overrides:
        for section, values in overrides.items():
            config[section].update(values)
    return config

first = build_config({"features": {"email": False}})
second = build_config()
print("First:", first)
print("Second:", second)
print("Default unchanged:", DEFAULT_CONFIG["features"]["email"])

"""
Case 5 - Industrial:
Production code often has a default config that must never be edited.
build_config starts by deep-copying the defaults.
Overrides change only the returned copy.
The shared default stays clean for the next caller.
"""
