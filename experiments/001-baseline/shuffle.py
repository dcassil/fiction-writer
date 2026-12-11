"""Blind the outputs: copy outputs/<condition>/* to blind/NN.md in random order
and write the answer key to key.csv. Run from this folder: python3 shuffle.py
"""
import csv
import random
import shutil
import sys
from pathlib import Path

here = Path(__file__).resolve().parent
outputs = here / "outputs"
blind = here / "blind"
key = here / "key.csv"

files = sorted(p for p in outputs.glob("*/*") if p.is_file() and not p.name.startswith("."))
if not files:
    sys.exit("No files found under outputs/<condition>/")
if blind.exists() or key.exists():
    sys.exit("blind/ or key.csv already exists. Move or delete them first so a key is never overwritten.")

random.shuffle(files)
blind.mkdir()
with key.open("w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["blind_no", "condition", "source_file"])
    for i, p in enumerate(files, 1):
        shutil.copyfile(p, blind / f"{i:02d}.md")
        w.writerow([f"{i:02d}", p.parent.name, p.name])

print(f"Blinded {len(files)} files into blind/. Answer key is key.csv; do not open it yet.")
