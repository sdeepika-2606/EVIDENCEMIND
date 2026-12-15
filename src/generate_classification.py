import csv
import json
import random
from pathlib import Path

random.seed(60)

output = Path("dataset/classification")
output.mkdir(parents=True, exist_ok=True)

examples = {
    "CDR": [
        "Repeated calls between two unknown numbers",
        "Frequent calls occurring late at night",
        "Unusual call frequency with a single contact",
    ],
    "IPDR": [
        "Repeated network connections to an unfamiliar IP",
        "Unusual outbound traffic volume",
        "Frequent connections to suspicious ports",
    ],
    "CAF": [
        "Subscriber identity details associated with a phone number",
        "SIM registration information requiring verification",
    ],
    "CHAT": [
        "Messages discussing an unusual financial transaction",
        "Repeated communication about a suspicious activity",
    ],
    "EMAIL": [
        "Email containing a suspicious attachment reference",
        "Repeated emails from an unfamiliar sender",
    ],
    "SYSTEM_LOG": [
        "Multiple failed login attempts",
        "Unusual privilege escalation event",
        "Unexpected access to a restricted resource",
    ],
}

rows = []
for category, descriptions in examples.items():
    for description in descriptions:
        rows.append({
            "evidence_type": category,
            "description": description,
            "classification": category,
            "source": "synthetic",
        })

random.shuffle(rows)

with open(output / "classification_examples.jsonl", "w") as f:
    for row in rows:
        f.write(json.dumps(row) + "\n")

print("Classification examples:", len(rows))
print("Evidence categories:", len(examples))
print("Output: dataset/classification/classification_examples.jsonl")
