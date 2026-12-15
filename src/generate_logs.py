import json
import random
from datetime import datetime, timedelta
from pathlib import Path

random.seed(47)

OUTPUT = Path("dataset/raw/logs/system_network_logs.jsonl")
OUTPUT.parent.mkdir(parents=True, exist_ok=True)

events = [
    ("LOGIN_SUCCESS", "User login successful"),
    ("LOGIN_FAILED", "Authentication failed"),
    ("FILE_ACCESS", "File accessed"),
    ("FILE_MODIFIED", "File modified"),
    ("FIREWALL_ALLOW", "Network connection allowed"),
    ("FIREWALL_DENY", "Network connection denied"),
    ("DNS_QUERY", "DNS lookup performed"),
    ("CONNECTION_CLOSED", "Network connection closed")
]

base_time = datetime(2026, 1, 1, 0, 0)
records = []

for i in range(1000):
    event_type, description = random.choice(events)
    timestamp = base_time + timedelta(minutes=random.randint(0, 43200))

    records.append({
        "log_id": f"LOG{i+1:04d}",
        "timestamp": timestamp.isoformat(),
        "host": f"HOST{random.randint(1, 30):02d}",
        "source_ip": f"10.0.{random.randint(1, 20)}.{random.randint(2, 254)}",
        "event_type": event_type,
        "description": description,
        "severity": random.choice(["INFO", "WARNING", "ERROR"]),
        "user": f"user{random.randint(1, 100):03d}"
    })

with OUTPUT.open("w") as file:
    for record in records:
        file.write(json.dumps(record) + "\n")

print(f"Generated {len(records)} synthetic system/network logs")
print(f"Saved to: {OUTPUT}")
