import os

ENTRY = "Shipping Friday just gives the bug the weekend to mature, so Monday-me inherits logs, not surprises."

assert len(ENTRY) <= 140, len(ENTRY)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")

print(ENTRY)
