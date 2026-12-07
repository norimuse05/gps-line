import os

LINE = "Recalculating\u2026 in 300 metres, turn left, then left again, then left again, until we both agree this was the plan."

os.makedirs("/output", exist_ok=True)
# Strip surrounding whitespace and validate against the 1-200 char, no-newline gate.
text = LINE.strip()
assert 1 <= len(text) <= 200 and "\n" not in text
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(text + "\n")
