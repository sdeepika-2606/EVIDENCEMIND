import json
import random
from datetime import datetime, timedelta
from pathlib import Path

random.seed(46)

OUTPUT = Path("dataset/raw/emails/email_records.jsonl")
OUTPUT.parent.mkdir(parents=True, exist_ok=True)

subjects = [
    "Project Status Update",
    "Account Verification",
    "Network Maintenance",
    "Meeting Schedule",
    "Document Submission",
    "Security Review"
]

bodies = [
    "Please review the attached project report.",
    "Your account verification request is being processed.",
    "Network maintenance is scheduled for tomorrow.",
    "The meeting has been rescheduled to next week.",
    "Please confirm receipt of the submitted document.",
    "Kindly review the security observations and share feedback."
]

base_time = datetime(2026, 1, 1, 9, 0)
records = []

for i in range(1000):
    timestamp = base_time + timedelta(minutes=random.randint(0, 43200))

    records.append({
        "email_id": f"EMAIL{i+1:04d}",
        "sender": f"user{random.randint(1, 100)}@example.test",
        "recipient": f"user{random.randint(101, 200)}@example.test",
        "timestamp": timestamp.isoformat(),
        "subject": random.choice(subjects),
        "body": random.choice(bodies),
        "attachment": random.choice(["none", "report.pdf", "document.txt"])
    })

with OUTPUT.open("w") as file:
    for record in records:
        file.write(json.dumps(record) + "\n")

print(f"Generated {len(records)} synthetic email records")
print(f"Saved to: {OUTPUT}")
