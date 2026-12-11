"""Blind a test's outputs.

Usage, from the experiments folder:  python3 shuffle.py test-1-baseline

Copies <test>/outputs/<condition>/* to <test>/blind/NN.txt in random order
and writes the answer key to <test>/key.csv.
"""
import csv
import random
import shutil
import sys
from pathlib import Path

if len(sys.argv) != 2:
    sys.exit("Usage: python3 shuffle.py <test-folder>")

test = (Path(__file__).resolve().parent / sys.argv[1]).resolve()
outputs = test / "outputs"
blind = test / "blind"
key = test / "key.csv"

if not outputs.is_dir():
    sys.exit(f"No outputs folder at {outputs}")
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
        shutil.copyfile(p, blind / f"{i:02d}.txt")
        w.writerow([f"{i:02d}", p.parent.name, p.name])

print(f"Blinded {len(files)} files into {blind}. The key is {key}; do not open it yet.")
