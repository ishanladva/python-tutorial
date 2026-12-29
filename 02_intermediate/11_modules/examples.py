"""Examples for topic 11: Modules.

Run this file with: python examples.py
"""

import datetime as dt
import importlib
import math
import random
import sys
from collections import Counter, defaultdict, deque
from datetime import date, timedelta
from itertools import combinations

import geometry
from geometry import shapes
from geometry.units import cm_to_inches

# ---------- Our own package ----------

print("Circle area:", round(shapes.circle_area(2), 2))
print("10 cm in inches:", round(cm_to_inches(10), 2))
print("Re-exported square_area:", geometry.square_area(3))
print("Module name inside the package:", shapes.__name__)
print("This script's __name__:", __name__)

# ---------- Where Python looks for modules ----------

print("First entry in sys.path:", sys.path[0])

# ---------- math ----------

print("sqrt(16) =", math.sqrt(16))
print("pi =", round(math.pi, 5))
print("hypot(3, 4) =", math.hypot(3, 4))
print("ceil(2.1) =", math.ceil(2.1), "floor(2.9) =", math.floor(2.9))

# ---------- random with a seed ----------

rng = random.Random(42)
rolls = []
for _ in range(5):
    rolls.append(rng.randint(1, 6))
print("Dice rolls:", rolls)
print("Random choice:", rng.choice(["red", "green", "blue"]))

# ---------- datetime ----------

today = date(2026, 12, 29)
print("Three days later:", today + timedelta(days=3))
print("Days until 2027:", (date(2027, 1, 1) - today).days)
print("Weekday:", today.strftime("%A"))
print("Using the alias:", dt.date(2000, 1, 1).isoformat())

# ---------- collections ----------

counts = Counter("mississippi")
print("Counter:", counts.most_common(2))

groups = defaultdict(list)
for word in ["apple", "avocado", "banana", "blueberry", "cherry"]:
    groups[word[0]].append(word)
print("Grouped:", dict(groups))

recent = deque(maxlen=3)  # keeps only the last 3 items
for number in range(1, 6):
    recent.append(number)
print("Last three:", list(recent))

# ---------- itertools ----------

print("Pairs:", list(combinations(["a", "b", "c"], 2)))

# ---------- importlib: import from a string ----------

module_name = "math"
function_name = "sqrt"
module = importlib.import_module(module_name)
func = getattr(module, function_name)
print("importlib sqrt(81) =", func(81))
