import json
import random
from datetime import datetime, timedelta
from pathlib import Path

random.seed(45)

OUTPUT = Path("dataset/raw/chats/chat_records.jsonl")
OUTPUT.parent.mkdir(parents=True, exist_ok=True)

messages = [
    "I will reach the office by 10 AM.",
    "Please send me the project document.",
    "The meeting has been moved to tomorrow.",
    "I received your email regarding the account.",
    "Let us discuss the network issue.",
    "Please confirm once the file is uploaded.",
    "I tried calling you but could not connect.",
    "The report is ready for review."
]

base_time = datetime(2026, 1, 1, 8, 0)
records = []

for i in range(1000):
    timestamp = base_time + timedelta(minutes=random.randint(0, 43200))

    records.append({
        "message_id": f"CHAT{i+1:04d}",
        "conversation_id": f"CONV{random.randint(1, 100):03d}",
        "sender": f"SIM{random.randint(1000, 1099)}",
        "receiver": f"SIM{random.randint(1100, 1199)}",
        "timestamp": timestamp.isoformat(),
        "message": random.choice(messages),
        "language": "English"
    })

with OUTPUT.open("w") as file:
    for record in records:
        file.write(json.dumps(record) + "\n")

print(f"Generated {len(records)} synthetic chat records")
print(f"Saved to: {OUTPUT}")
