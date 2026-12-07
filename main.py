import os

LINE = "Recalculating\u2026 in 300 metres, turn left, then left again, then left again, until we both agree this was the plan."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
