import csv
import math
from pathlib import Path
from collections import Counter

folder = Path("dataset/real/network/MachineLearningCVE")

for file in sorted(folder.glob("*.csv")):
    counts = Counter()

    with file.open(newline="", encoding="utf-8-sig", errors="replace") as f:
        for row in csv.DictReader(f):
            for column, value in row.items():
                try:
                    number = float(value.strip())
                    if not math.isfinite(number):
                        counts[column] += 1
                except ValueError:
                    if not value.strip():
                        counts[column] += 1

    print("\n" + file.name)
    print(dict(counts))
