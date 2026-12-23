import os
LINE = "Meets expectations, barely: I survived the year, but so did the plastic plant you watered in February while I sat dry beside it."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as fh:
    fh.write(LINE + "\n")
