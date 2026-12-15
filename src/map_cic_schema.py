import csv
import json
from pathlib import Path

source = Path("dataset/processed/cic_ids_2017")
output = Path("dataset/processed/common_schema")
output.mkdir(parents=True, exist_ok=True)

for path in sorted(source.glob("*.csv")):
    destination = output / f"{path.stem}.jsonl"
    count = 0

    with open(path, newline="", encoding="utf-8") as src, \
         open(destination, "w", encoding="utf-8") as dst:

        for index, row in enumerate(csv.DictReader(src), start=1):
            record = {
                "case_id": None,
                "evidence_id": f"CIC-{path.stem}-{index}",
                "evidence_type": "NETWORK",
                "source": "real",
                "timestamp": None,
                "entity_id": None,
                "event_type": row.get(" Label", "UNKNOWN"),
                "description": "CIC-IDS-2017 network flow record",
                "attributes": row,
                "classification": row.get(" Label", "UNKNOWN"),
                "confidence": None,
                "provenance": {
                    "dataset": "CIC-IDS-2017",
                    "file": path.name,
                    "row": index
                }
            }

            dst.write(json.dumps(record) + "\n")
            count += 1

    print(path.name, "->", count, "records")

print("\nCommon-schema mapping completed.")
