import csv
import json
from pathlib import Path

sources = {
    "CDR": ("dataset/raw/cdr/cdr_records.csv", "csv"),
    "IPDR": ("dataset/raw/ipdr/ipdr_records.csv", "csv"),
    "CAF": ("dataset/raw/caf/caf_records.csv", "csv"),
    "CHAT": ("dataset/raw/chats/chat_records.jsonl", "jsonl"),
    "EMAIL": ("dataset/raw/emails/email_records.jsonl", "jsonl"),
    "LOG": ("dataset/raw/logs/system_network_logs.jsonl", "jsonl"),
}

output = Path("dataset/processed/common_schema")
output.mkdir(parents=True, exist_ok=True)

for evidence_type, (filename, fmt) in sources.items():
    path = Path(filename)
    records = []

    with open(path, encoding="utf-8", newline="") as f:
        if fmt == "csv":
            records = list(csv.DictReader(f))
        else:
            records = [json.loads(line) for line in f if line.strip()]

    destination = output / f"{evidence_type.lower()}.jsonl"

    with open(destination, "w", encoding="utf-8") as f:
        for index, row in enumerate(records, 1):
            record = {
                "case_id": None,
                "evidence_id": f"SYN-{evidence_type}-{index}",
                "evidence_type": evidence_type,
                "source": "synthetic",
                "timestamp": row.get("timestamp"),
                "entity_id": None,
                "event_type": row.get("event_type", evidence_type),
                "description": f"Synthetic {evidence_type} evidence record",
                "attributes": row,
                "classification": None,
                "confidence": None,
                "provenance": {
                    "file": path.name,
                    "record": index
                }
            }
            f.write(json.dumps(record) + "\n")

    print(f"{evidence_type}: {len(records)} records mapped")

print("Synthetic mapping completed.")
