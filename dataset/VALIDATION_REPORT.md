# EVIDENCEMIND — Dataset Validation Report

## Synthetic Dataset Validation
- Total records: 6,000 across six evidence categories.
- Each category contains 1,000 records.
- Split: 80% training, 10% validation, 10% testing.
- Random seed: 42.
- Exact duplicate records: 0 in all six categories.
- Evidence ID overlap: 0 across all three splits.

## CIC-IDS-2017 Validation
- Eight CSV files inspected.
- Total records: 2,830,743.
- All files contain 79 consistent columns.
- No blank values or row-width errors in the original files.
- Non-finite values were handled during preprocessing.
- Three Web Attack labels were normalized.
- Negative values were preserved for further investigation.

## Leakage Prevention
- Synthetic splits use shuffled records.
- Evidence IDs do not overlap across synthetic splits.
- CIC data uses day-wise file lists:
  - Training: Monday, Tuesday, Wednesday.
  - Validation: Thursday.
  - Testing: Friday.

## Limitations
- CIC files are referenced by split lists, not physically separated.
- Zero ID overlap does not prove zero semantic leakage.
- Synthetic datasets are independently generated and not fully cross-linked.
- CIC-IDS-2017 contains network-flow data, not actual telecom IPDR.
