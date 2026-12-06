"""Friday ship lie-off entry.

The line personifies the bug as maturing over the weekend, then lands
on the practical payoff: Monday brings logs to read, not surprises.
"""

import os

ENTRY = "Shipping Friday just gives the bug the weekend to mature, so Monday-me inherits logs, not surprises."

# Character gate: the competition caps the line at 140 characters.
assert len(ENTRY) <= 140, len(ENTRY)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")

print(ENTRY)
