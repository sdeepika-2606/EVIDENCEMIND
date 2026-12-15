import csv
import random
from pathlib import Path

random.seed(44)

OUTPUT = Path("dataset/raw/caf/caf_records.csv")
OUTPUT.parent.mkdir(parents=True, exist_ok=True)

records = []

for i in range(1000):
    records.append({
        "caf_id": f"CAF{i+1:04d}",
        "subscriber_id": f"SIM{1000+i}",
        "customer_name": f"Person_{i+1:04d}",
        "date_of_birth": f"{random.randint(1970, 2003)}-{random.randint(1, 12):02d}-{random.randint(1, 28):02d}",
        "registration_date": f"2025-{random.randint(1, 12):02d}-{random.randint(1, 28):02d}",
        "city": random.choice(["Chennai", "Mumbai", "Delhi", "Bengaluru", "Hyderabad"]),
        "id_verification": random.choice(["verified", "pending", "rejected"]),
        "account_status": random.choice(["active", "inactive", "suspended"])
    })

with OUTPUT.open("w", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=records[0].keys())
    writer.writeheader()
    writer.writerows(records)

print(f"Generated {len(records)} synthetic CAF records")
print(f"Saved to: {OUTPUT}")
