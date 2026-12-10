# The Funniest One-Line Excuse for Being Late
import os

LINE = "Sorry I'm late — my alarm and I are in couples therapy, and today it chose silence as a boundary."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as fh:
    fh.write(LINE)  # one line
