import csv
import random
from datetime import datetime, timedelta
from pathlib import Path

random.seed(43)

OUTPUT = Path("dataset/raw/ipdr/ipdr_records.csv")
OUTPUT.parent.mkdir(parents=True, exist_ok=True)

records = []
base_time = datetime(2026, 1, 1, 0, 0, 0)

for i in range(1000):
    start = base_time + timedelta(minutes=random.randint(0, 60 * 24 * 30))

    records.append({
        "record_id": f"IPDR{i+1:04d}",
        "subscriber_id": f"SIM{random.randint(1000, 1099)}",
        "source_ip": f"10.0.{random.randint(1, 20)}.{random.randint(2, 254)}",
        "destination_ip": f"192.168.{random.randint(1, 20)}.{random.randint(2, 254)}",
        "timestamp": start.isoformat(),
        "duration_seconds": random.randint(5, 7200),
        "protocol": random.choice(["HTTP", "HTTPS", "DNS", "FTP", "SSH"]),
        "upload_bytes": random.randint(100, 5000000),
        "download_bytes": random.randint(100, 10000000),
        "session_status": random.choice(["completed", "timeout", "failed"])
    })

with OUTPUT.open("w", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=records[0].keys())
    writer.writeheader()
    writer.writerows(records)

print(f"Generated {len(records)} synthetic IPDR records")
print(f"Saved to: {OUTPUT}")
