import json
from pathlib import Path

events = [
    {
        "case_id": "CASE001",
        "event_id": "EVT001",
        "timestamp": "2026-12-10T09:00:00",
        "evidence_type": "CDR",
        "description": "Outgoing call recorded",
        "source": "synthetic"
    },
    {
        "case_id": "CASE001",
        "event_id": "EVT002",
        "timestamp": "2026-12-10T09:15:00",
        "evidence_type": "IPDR",
        "description": "Network connection recorded",
        "source": "synthetic"
    },
    {
        "case_id": "CASE001",
        "event_id": "EVT003",
        "timestamp": "2026-12-10T09:30:00",
        "evidence_type": "CHAT",
        "description": "Chat message recorded",
        "source": "synthetic"
    },
    {
        "case_id": "CASE001",
        "event_id": "EVT004",
        "timestamp": "2026-12-10T10:00:00",
        "evidence_type": "SYSTEM_LOG",
        "description": "Login event recorded",
        "source": "synthetic"
    }
]

events.sort(key=lambda x: x["timestamp"])

output = Path("dataset/timeline")
output.mkdir(parents=True, exist_ok=True)

with open(output / "timeline_examples.jsonl", "w") as f:
    for event in events:
        f.write(json.dumps(event) + "\n")

print("Timeline events:", len(events))
print("Output: dataset/timeline/timeline_examples.jsonl")
