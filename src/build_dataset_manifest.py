import json
from pathlib import Path

root = Path("dataset/processed/common_schema")
manifest = root / "dataset_manifest.json"

files = sorted(root.glob("*.jsonl"))
summary = []

for path in files:
    count = sum(1 for _ in open(path, encoding="utf-8"))
    summary.append({
        "file": path.name,
        "records": count
    })

with open(manifest, "w", encoding="utf-8") as f:
    json.dump(summary, f, indent=2)

print("Manifest created:", manifest)
for item in summary:
    print(item["file"], item["records"])
print("Total:", sum(x["records"] for x in summary))
