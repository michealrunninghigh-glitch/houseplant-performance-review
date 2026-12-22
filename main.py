import os
LINE = "Annual review: Needs Improvement. Watering is guest-triggered, my light is TV-adjacent, and I was dusted only for your dinner party; Q4 goal: care with no audience."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as fh:
    fh.write(LINE + "\n")
