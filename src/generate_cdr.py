import csv
import random
from datetime import datetime, timedelta
from pathlib import Path

random.seed(42)

OUTPUT = Path("dataset/raw/cdr/cdr_records.csv")
OUTPUT.parent.mkdir(parents=True, exist_ok=True)

records = []
base_time = datetime(2026, 1, 1, 8, 0, 0)

for i in range(1000):
    start = base_time + timedelta(minutes=random.randint(0, 60 * 24 * 30))
    duration = random.randint(10, 1800)

    records.append({
        "record_id": f"CDR{i+1:04d}",
        "caller": f"SIM{random.randint(1000, 1099)}",
        "receiver": f"SIM{random.randint(1100, 1199)}",
        "timestamp": start.isoformat(),
        "duration_seconds": duration,
        "call_type": random.choice(["incoming", "outgoing"]),
        "status": random.choice(["answered", "missed", "rejected"]),
        "cell_tower": f"TOWER{random.randint(1, 20):02d}"
    })

with OUTPUT.open("w", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=records[0].keys())
    writer.writeheader()
    writer.writerows(records)

print(f"Generated {len(records)} synthetic CDR records")
print(f"Saved to: {OUTPUT}")
