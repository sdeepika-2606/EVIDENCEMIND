import json
from pathlib import Path

examples = [
    {
        "case_id": "CASE001",
        "question": "Is the recorded communication unusual?",
        "observations": [
            "Multiple calls appear within a short period",
            "Related network activity is recorded"
        ],
        "reasoning": "The records suggest a pattern worth investigating, but do not independently establish suspicious intent.",
        "conclusion": "Further investigation required",
        "confidence": "undetermined",
        "source": "synthetic"
    },
    {
        "case_id": "CASE002",
        "question": "Does the login activity require investigation?",
        "observations": [
            "Several failed login attempts are recorded",
            "A subsequent successful login is recorded"
        ],
        "reasoning": "The sequence may indicate attempted unauthorized access. Account ownership and access context require verification.",
        "conclusion": "Potential security incident",
        "confidence": "undetermined",
        "source": "synthetic"
    }
]

output = Path("dataset/reasoning")
output.mkdir(parents=True, exist_ok=True)

with open(output / "reasoning_examples.jsonl", "w") as f:
    for item in examples:
        f.write(json.dumps(item) + "\n")

print("Reasoning examples:", len(examples))
print("Output: dataset/reasoning/reasoning_examples.jsonl")
