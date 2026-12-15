# EVIDENCEMIND — Dataset Sources and Limitations

## 1. Real Dataset: CIC-IDS-2017

Source: Canadian Institute for Cybersecurity (CIC)
Official URL: https://www.unb.ca/cic/datasets/ids-2017.html

Downloaded file: MachineLearningCSV.zip
Extracted CSV files: 8
Total records: 2,830,743
Columns: 79
Label categories: 15

Purpose:
Network intrusion detection and traffic classification.

Important limitations:
- This is network-flow data, not actual telecom IPDR.
- The dataset contains class imbalance.
- Non-finite values exist in Flow Bytes/s and Flow Packets/s.
- Negative values require validation before preprocessing.
- Three Web Attack labels contain replacement characters.
- Duplicate records have been identified.

## 2. Synthetic Datasets

Generated locally using Python scripts.

| Evidence Type | Records | Output |
|---|---:|---|
| CDR | 1,000 | cdr_records.csv |
| IPDR | 1,000 | ipdr_records.csv |
| CAF | 1,000 | caf_records.csv |
| Chats | 1,000 | chat_records.jsonl |
| Emails | 1,000 | email_records.jsonl |
| System/Network Logs | 1,000 | system_network_logs.jsonl |

Total synthetic records: 6,000

All synthetic records are generated data and must not be represented as real-world evidence.

## 3. Data Integrity

Original downloaded CIC-IDS-2017 files are preserved.
Cleaning and normalization will be performed on separate processed copies.

## 4. Research Reference

Sharafaldin, I., Lashkari, A. H., and Ghorbani, A. A.
"Toward Generating a New Intrusion Detection Dataset and
Intrusion Traffic Characterization."
ICISSP, 2018.
