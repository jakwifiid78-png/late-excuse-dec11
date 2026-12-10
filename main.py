"""The Funniest One-Line Excuse for Being Late — make.fun entry."""
import os

ENTRY = (
    "Sorry I'm late — my alarm and I are in couples therapy, "
    "and today it chose silence as a boundary."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
    f.write(ENTRY)
