import csv
from pathlib import Path
from collections import Counter

folder = Path("dataset/real/network/MachineLearningCVE")

for file in sorted(folder.glob("*.csv")):
    counts = Counter()
    with file.open(newline="", encoding="utf-8-sig", errors="replace") as f:
        for row in csv.DictReader(f):
            counts[row[" Label"].strip()] += 1

    print(f"\n{file.name}")
    for label, count in counts.items():
        print(f"  {label}: {count}")
