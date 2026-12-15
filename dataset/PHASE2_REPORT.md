# EVIDENCEMIND — Phase 2: Dataset Creation and Preparation

## 1. Objective
Build a structured evidence dataset combining synthetic investigative records and real public network-flow data for AI-based digital forensic analysis.

## 2. Synthetic Datasets
Six synthetic datasets were generated with 1,000 records each:

- Call Detail Records (CDR)
- Internet Protocol Detail Records (IPDR)
- Customer Application Forms (CAF)
- Chat messages
- Emails
- System and network logs

Total: 6,000 synthetic records.

## 3. Real Dataset
CIC-IDS-2017 was obtained from the Canadian Institute for Cybersecurity.

- 8 CSV files
- 2,830,743 network-flow records
- 79 columns per file
- 15 traffic labels

This is network intrusion detection data, not actual telecom IPDR.

## 4. Preprocessing
- Preserved original raw datasets.
- Created processed CIC-IDS-2017 copies.
- Handled non-finite numeric values.
- Normalized three Web Attack labels.
- Preserved negative values for further investigation.
- Documented dataset sources and limitations.

## 5. Common Evidence Schema
Created a common schema supporting:
case_id, evidence_id, evidence_type, source, timestamp,
entity_id, event_type, description, attributes,
classification, confidence and provenance.

Mapped all six synthetic datasets and all eight CIC files into JSONL records.

## 6. Example Datasets
Created initial illustrative examples for:
- Evidence classification
- Cross-evidence correlation
- Timeline reconstruction
- Investigative reasoning

These examples are preliminary and are not a large, fully cross-linked training corpus.

## 7. Dataset Splitting
Synthetic datasets:
- Training: 4,800 records (80%)
- Validation: 600 records (10%)
- Testing: 600 records (10%)
- Fixed random seed: 42

CIC-IDS-2017 day-wise split lists:
- Training: Monday, Tuesday and Wednesday
- Validation: Thursday
- Testing: Friday

CIC files are currently referenced through split lists and have not been physically separated.

## 8. Validation and Leakage Checks
- All six synthetic datasets contain 1,000 records each.
- No exact duplicate synthetic records were detected.
- No evidence_id overlap was detected across synthetic splits.
- CIC CSV structure and labels were inspected.
- CIC preprocessing was verified.

These checks do not establish zero semantic or event-level leakage.

## 9. Dataset Limitations
- Synthetic evidence records are independently generated and are not fully cross-linked.
- Initial classification, correlation, timeline and reasoning examples are illustrative.
- CIC-IDS-2017 represents network-flow traffic, not telecom IPDR.
- Rare CIC attack classes are highly imbalanced.
- CIC day-wise split lists still need to be applied during model-data loading.

## 10. Phase 2 Outcome
The initial dataset preparation stage produced 6,000 synthetic records and 2,830,743 real public network-flow records, established a common evidence schema, created preliminary investigative examples, and prepared initial dataset splits.

Further scenario-based evidence correlation, model-ready feature preparation and evaluation will be addressed in subsequent development phases.
