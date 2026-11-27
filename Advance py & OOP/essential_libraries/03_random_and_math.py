import math
import random
import secrets

dice = random.randint(1, 6)
print("Dice:", dice)
print("Square root of 81:", math.sqrt(81))
print("Ceiling of 4.2:", math.ceil(4.2))

"""
Case 1 - Easy:
random.randint(1, 6) picks a whole number from 1 to 6.
math.sqrt() returns the square root of a number.
math.ceil() rounds a decimal up to the next whole number.
The random result changes each time the program runs.
"""

deck = ["A", "2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K"]
random.shuffle(deck)
print("Shuffled:", deck[:5])
winners = random.sample(["Ali", "Sara", "Mia", "John", "Omar"], 2)
print("Winners:", winners)

"""
Case 2 - Medium:
shuffle() changes the order of a list in place.
Slicing shows the first five cards after the shuffle.
sample() picks unique winners without repeating a person.
This is useful for games, draws, and test data.
"""

random.seed(42)
first = [random.randint(1, 10) for _ in range(3)]
random.seed(42)
second = [random.randint(1, 10) for _ in range(3)]
print("First:", first)
print("Second:", second)
print("Same sequence?", first == second)

"""
Case 3 - Advanced:
seed() sets the starting point for the random generator.
Using the same seed twice produces the same sequence.
That makes tests repeatable when random data is involved.
The two lists match, so the comparison prints True.
"""

weights = [0.5, 0.3, 0.2]
plans = ["basic", "plus", "pro"]
assignments = random.choices(plans, weights=weights, k=5)
print("Assignments:", assignments)
print("Log growth:", round(math.log(1000, 10), 2))
print("Product:", math.prod([2, 3, 4]))

"""
Case 4 - Extra:
choices() can pick values with different weights.
The weights make the basic plan appear more often.
math.log() helps with growth calculations and scales.
math.prod() multiplies all numbers in a collection.
"""

def make_otp(length=6):
    return "".join(str(secrets.randbelow(10)) for _ in range(length))

def sample_size(baseline, lift):
    z = 1.96
    p1 = baseline
    p2 = baseline * (1 + lift)
    pooled = (p1 + p2) / 2
    return math.ceil((z ** 2 * 2 * pooled * (1 - pooled)) / ((p2 - p1) ** 2))

print("OTP:", make_otp())
print("Needed sample per group:", sample_size(0.10, 0.20))
print("Random test group:", random.choice(["A", "B"]))

"""
Case 5 - Industrial:
Real systems use the secrets module for codes that must be hard to guess.
randbelow(10) gives each digit a fair chance.
The sample size formula uses maths to plan an A/B test.
random.choice is still fine for assigning a non-secret test group.
"""
