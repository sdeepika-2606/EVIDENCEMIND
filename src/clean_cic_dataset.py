import csv
import glob
import math
from pathlib import Path

source = Path("dataset/real/network/MachineLearningCVE")
output = Path("dataset/processed/cic_ids_2017")
output.mkdir(parents=True, exist_ok=True)

label_map = {
    "Web Attack � Brute Force": "Web Attack - Brute Force",
    "Web Attack � XSS": "Web Attack - XSS",
    "Web Attack � Sql Injection": "Web Attack - Sql Injection",
}

for path in sorted(source.glob("*.csv")):
    destination = output / path.name
    replaced = 0
    normalized = 0

    with open(path, newline="", encoding="utf-8-sig") as src:
        reader = csv.DictReader(src)

        with open(destination, "w", newline="", encoding="utf-8") as dst:
            writer = csv.DictWriter(dst, fieldnames=reader.fieldnames)
            writer.writeheader()

            for row in reader:
                for column, value in row.items():
                    if column == " Label":
                        cleaned = label_map.get(value.strip(), value.strip())
                        if cleaned != value:
                            normalized += 1
                        row[column] = cleaned
                        continue

                    try:
                        number = float(value)
                        if not math.isfinite(number):
                            row[column] = ""
                            replaced += 1
                    except (ValueError, TypeError):
                        pass

                writer.writerow(row)

    print(f"{path.name}: non-finite values handled={replaced}, labels normalized={normalized}")

print("\nProcessed files saved to:", output)
print("Original CIC files remain unchanged.")
