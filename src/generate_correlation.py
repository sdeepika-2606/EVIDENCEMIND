import json
from pathlib import Path

scenarios = [
    {
        "case_id": "CASE001",
        "evidence": ["CDR001", "IPDR001", "CHAT001"],
        "relationship": "Communication and network activity",
        "explanation": "Call activity and network connections occur within the same investigation window. Chat records provide additional context.",
        "confidence": "requires_verification"
    },
    {
        "case_id": "CASE002",
        "evidence": ["EMAIL002", "LOG002"],
        "relationship": "Email and system access",
        "explanation": "An email event and a system access event are associated with the same investigation.",
        "confidence": "requires_verification"
    },
    {
        "case_id": "CASE003",
        "evidence": ["CAF003", "CDR003", "IPDR003"],
        "relationship": "Subscriber and communication activity",
        "explanation": "Subscriber registration information can provide context for communication and network records.",
        "confidence": "requires_verification"
    }
]

output = Path("dataset/correlation")
output.mkdir(parents=True, exist_ok=True)

with open(output / "correlation_examples.jsonl", "w") as f:
    for item in scenarios:
        item["source"] = "synthetic"
        f.write(json.dumps(item) + "\n")

print("Correlation scenarios:", len(scenarios))
print("Output: dataset/correlation/correlation_examples.jsonl")
