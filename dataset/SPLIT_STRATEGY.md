# EVIDENCEMIND — Dataset Split Strategy

## 1. Synthetic Evidence Datasets

Six synthetic datasets containing 6,000 records were divided into:

- Training: 80% (4,800 records)
- Validation: 10% (600 records)
- Testing: 10% (600 records)

A fixed random seed (42) was used for reproducibility.

## 2. Real Network Dataset — CIC-IDS-2017

The dataset is divided by capture day:

- Training: Monday, Tuesday and Wednesday
- Validation: Thursday
- Testing: Friday

The split file lists are stored in dataset/splits/.

The large JSONL files remain in the common_schema directory.
They have not yet been physically separated.

## 3. Leakage Checks

- No evidence_id overlap between synthetic splits.
- No exact duplicate records found in the six synthetic datasets.
- CIC day-wise separation reduces same-day traffic overlap.

## 4. Limitations

- CIC split lists are references, not separate physical datasets.
- Synthetic evidence records are independently generated and are not fully cross-linked.
- Zero evidence ID overlap does not guarantee zero semantic or event-level leakage.
- CIC-IDS-2017 represents network-flow evidence, not actual telecom IPDR.
