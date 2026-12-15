
 <div align="center">

<img src="EVIDENCEMIND%20Cyber%20Forensics%20Emblem.png" alt="EVIDENCEMIND Cyber Forensics Emblem" width="850"/>

# EVIDENCEMIND

### Adaptive Intelligence for Digital Forensic Evidence Analysis

**An AI-powered approach to digital evidence classification, correlation, timeline reconstruction, and explainable forensic investigation.**

[![Project](https://img.shields.io/badge/Project-EVIDENCEMIND-7657FF)](https://github.com/sdeepika-2606/EVIDENCEMIND)
[![Domain](https://img.shields.io/badge/Domain-Digital%20Forensics-1677FF)](https://github.com/sdeepika-2606/EVIDENCEMIND)
[![AI](https://img.shields.io/badge/AI-Adaptive%20Intelligence-8A2BE2)](https://github.com/sdeepika-2606/EVIDENCEMIND)
[![Status](https://img.shields.io/badge/Status-Under%20Development-orange)](https://github.com/sdeepika-2606/EVIDENCEMIND)

</div>

---

## 1. Overview

**EVIDENCEMIND** is an adaptive intelligence project focused on assisting digital forensic investigations through AI-driven evidence analysis.

Modern digital investigations involve large volumes of heterogeneous information collected from multiple sources. Investigators often need to examine communication records, subscriber information, network activity, digital conversations, emails, and system logs independently before identifying meaningful relationships.

EVIDENCEMIND aims to bring these different evidence sources into a unified analytical workflow.

The project focuses on transforming fragmented digital evidence into structured, traceable, and explainable investigative insights.

Its central objectives are to:

- Classify heterogeneous digital evidence.
- Extract relevant information from different evidence formats.
- Reconstruct chronological event timelines.
- Correlate information across multiple evidence sources.
- Identify unusual activities and potential anomalies.
- Generate explainable forensic analysis.
- Highlight missing information, uncertainty, and evidentiary gaps.
- Preserve source provenance and analytical traceability.

EVIDENCEMIND is designed as a forensic decision-support system. It does not replace qualified investigators or independently establish criminal responsibility.

## 2. Problem Statement

Digital forensic investigations frequently involve evidence distributed across different devices, communication channels, service providers, and network infrastructure.

Examples include:

- Call Detail Records (CDR).
- Internet Protocol Detail Records (IPDR).
- Customer Application Forms (CAF).
- Chat conversations.
- Email communications.
- System and network logs.
- Network traffic records.

Examining these sources independently can make it difficult to identify relationships, establish event sequences, and understand the broader context of an incident.

The major challenges include:

1. **Evidence fragmentation:** Information is distributed across multiple formats and sources.
2. **Timeline complexity:** Events must be organized and examined chronologically.
3. **Cross-source correlation:** Related entities and activities must be identified across different records.
4. **Anomaly identification:** Unusual activities may be difficult to recognize through manual inspection.
5. **Explainability:** Investigative findings must be supported by identifiable evidence.
6. **Evidence gaps:** Missing records and insufficient information must be explicitly recognized.
7. **Data integrity and provenance:** Every analytical observation should remain traceable to its original source.

## 3. Proposed Solution

EVIDENCEMIND proposes an AI-assisted forensic analysis workflow that processes heterogeneous evidence through a common representation and applies specialized analytical capabilities.

### Core capabilities

| Capability | Description |
|---|---|
| Evidence Classification | Identifies and categorizes different evidence types. |
| Evidence Extraction | Extracts relevant fields and information from supported records. |
| Timeline Reconstruction | Organizes events using available timestamps. |
| Evidence Correlation | Identifies potential relationships across evidence sources. |
| Network Traffic Analysis | Examines network-flow records and intrusion-related patterns. |
| Anomaly Detection | Identifies unusual or suspicious activity for further investigation. |
| Forensic Reasoning | Produces evidence-grounded analytical summaries. |
| Evidence Gap Analysis | Highlights missing information and unresolved questions. |
| Explainability | Separates observed facts from hypotheses and communicates uncertainty. |

### Intended analytical workflow

```text
       DIGITAL EVIDENCE SOURCES
                  |
                  v
       Evidence Collection
                  |
                  v
        Format Identification
                  |
                  v
       Evidence Extraction
                  |
                  v
       Common Evidence Schema
                  |
          +-------+-------+
          |       |       |
          v       v       v
      Timeline  Correlation  Anomaly
    Reconstruction Analysis Detection
          |       |       |
          +-------+-------+
                  |
                  v
        Forensic Reasoning
                  |
                  v
       Explainable Analysis
                  |
                  v
       Evidence Gap Assessment
                  |
                  v
       Structured Investigation
               Output
```

This represents the intended system workflow; individual application and inference components are still under development.

## 4. Evidence Sources and Datasets

The dataset engineering phase combines fictional synthetic forensic records with a publicly available network intrusion detection dataset.

### 4.1 Synthetic forensic datasets

Six synthetic datasets have been generated, each containing 1,000 records.

| Dataset | Description | Format | Records |
|---|---|---|---:|
| CDR | Call-related communication records | CSV | 1,000 |
| IPDR | Internet protocol activity records | CSV | 1,000 |
| CAF | Subscriber information records | CSV | 1,000 |
| Chats | Digital conversation records | JSONL | 1,000 |
| Emails | Email communication records | JSONL | 1,000 |
| Logs | System and network activity records | JSONL | 1,000 |
| **Total** | | | **6,000** |

These records are synthetically generated for experimentation, development, and testing. They are not actual subscriber records or evidence from real investigations.

The synthetic datasets are independently generated and should not be assumed to represent fully cross-linked real-world investigation cases.

### 4.2 Real-world network dataset: CIC-IDS-2017

EVIDENCEMIND incorporates the **CIC-IDS-2017** dataset from the Canadian Institute for Cybersecurity.

Dataset source:

https://www.unb.ca/cic/datasets/ids-2017.html

Dataset characteristics:

| Property | Details |
|---|---|
| Dataset | CIC-IDS-2017 |
| Original records | 2,830,743 |
| Features | 78 network traffic features |
| Label column | 1 |
| Total columns | 79 |
| Labels | 15 traffic labels |
| Data type | Network-flow intrusion detection data |

The dataset contains benign traffic and multiple categories of malicious network activity.

It supports experimentation involving network traffic classification, intrusion detection, and anomaly-related analysis.

**Important distinction:** CIC-IDS-2017 is a network-flow intrusion detection dataset. It is not a telecommunications IPDR dataset. It is used as a separate network security evidence source.

The original dataset and processed copies are maintained locally and excluded from GitHub because of their large storage requirements.

## 5. Common Evidence Schema

To support heterogeneous evidence processing, EVIDENCEMIND defines a common evidence representation.

Documentation:

[`dataset/COMMON_SCHEMA.md`](dataset/COMMON_SCHEMA.md)

The schema includes:

| Field | Purpose |
|---|---|
| `case_id` | Investigation or case identifier |
| `evidence_id` | Unique evidence record identifier |
| `evidence_type` | Type of digital evidence |
| `source` | Original evidence source |
| `timestamp` | Event timestamp, when available |
| `entity_id` | Associated entity identifier, when available |
| `event_type` | Event classification |
| `description` | Human-readable event description |
| `attributes` | Original source-specific attributes |
| `classification` | Assigned classification, when available |
| `confidence` | Confidence value, when available |
| `provenance` | Information about the source and record origin |

The original source-specific attributes are retained within the common representation to support traceability and future analysis.

Not every source contains all fields. Missing information is not treated as verified information.

## 6. Dataset Engineering Pipeline

The dataset engineering workflow includes the following stages:

1. Synthetic dataset generation.
2. Acquisition of the CIC-IDS-2017 dataset.
3. Dataset inspection and structural validation.
4. Handling of invalid and non-finite numeric values.
5. Label normalization.
6. Mapping of heterogeneous records into the common evidence schema.
7. Creation of deterministic synthetic dataset splits.
8. Definition of day-based CIC-IDS-2017 splits.
9. Dataset validation and documentation.
10. Preparation of initial classification, correlation, timeline, and reasoning examples.

### 6.1 Data preprocessing

The CIC-IDS-2017 preprocessing workflow includes:

- Inspection of original CSV structures.
- Verification of column consistency.
- Examination of missing and invalid values.
- Handling of non-finite values in network-flow features.
- Normalization of malformed Web Attack label strings.
- Preservation of original source data.
- Generation of processed dataset copies.

Negative feature values are preserved rather than automatically removed because some values may represent dataset-specific sentinel values.

### 6.2 Dataset splitting

Synthetic datasets use a deterministic 80/10/10 split.

| Split | Records per source | Total records |
|---|---:|---:|
| Training | 800 | 4,800 |
| Validation | 100 | 600 |
| Testing | 100 | 600 |
| **Total** | **1,000** | **6,000** |

A fixed random seed is used to support reproducibility.

CIC-IDS-2017 uses a day-based split strategy:

| Split | Included traffic files |
|---|---|
| Training | Monday, Tuesday, Wednesday |
| Validation | Thursday Web Attacks and Thursday Infiltration |
| Testing | Friday Morning, Friday DDoS and Friday PortScan |

The CIC split is currently maintained through file lists rather than physically separated datasets.

See [`dataset/SPLIT_STRATEGY.md`](dataset/SPLIT_STRATEGY.md) for details.

## 7. AI Model Development

EVIDENCEMIND includes a separate adaptive model development workflow using the Adaption Labs AutoScientist platform.

### Training configuration

| Parameter | Configuration |
|---|---|
| Base model | Qwen/Qwen3.6-35B-A3B |
| Training approach | Supervised Fine-Tuning (SFT) |
| Fine-tuning method | LoRA |
| LoRA rank | 64 |
| LoRA alpha | 128 |
| Learning rate | 0.0001 |
| Epochs | 5 |
| Scheduler | Cosine |
| Warmup ratio | 0.05 |
| Training objective | Instruction tuning |

The model development dataset focuses on digital forensic analysis instructions and structured evidence-grounded responses.

### Dataset augmentation

The initial instruction dataset was expanded through two augmentation categories:

- Technology-domain expansion.
- General-purpose diversity expansion.

The training workflow was configured with 20,000 augmented examples.

The intended model capabilities include:

- Understanding forensic evidence analysis instructions.
- Producing structured analytical responses.
- Distinguishing verified facts from hypotheses.
- Identifying uncertainty and missing information.
- Maintaining evidence provenance in analytical outputs.
- Avoiding unsupported investigative conclusions.

**Training and evaluation are ongoing.** Final model performance, training metrics, inference results, and deployment details will be published only after the corresponding runs have completed and the results have been verified.

## 8. Explainability and Responsible Forensic Reasoning

Explainability is an important design principle of EVIDENCEMIND.

The system aims to distinguish the following categories:

| Category | Meaning |
|---|---|
| Observed Fact | Information directly supported by an available evidence record |
| Analytical Hypothesis | A possible interpretation requiring further verification |
| Correlation | A potential relationship between multiple evidence records |
| Uncertainty | An aspect that cannot be established confidently |
| Evidence Gap | Missing information that limits the investigation |
| Provenance | The origin of the evidence supporting an observation |

The system must not invent missing records, timestamps, identities, or relationships.

A correlation between two records does not automatically establish causation or prove that the records belong to the same individual.

All analytical outputs require independent examination and verification.

## 9. Evaluation Strategy

EVIDENCEMIND will be evaluated across multiple dimensions as implementation progresses.

### 9.1 Classification evaluation

Planned evaluation metrics:

- Accuracy.
- Precision.
- Recall.
- Macro F1-score.
- Per-class performance.

### 9.2 Timeline evaluation

Planned evaluation:

- Timestamp extraction correctness.
- Chronological ordering accuracy.
- Missing timestamp handling.
- Event sequence consistency.

### 9.3 Evidence correlation evaluation

Planned evaluation:

- Correct relationship identification.
- False correlation rate.
- Entity matching accuracy.
- Cross-source consistency.

### 9.4 Forensic reasoning evaluation

Planned evaluation:

- Factual consistency.
- Evidence-grounded explanations.
- Provenance preservation.
- Hypothesis and fact separation.
- Uncertainty recognition.
- Evidence-gap identification.
- Unsupported claim detection.

No final benchmark scores are claimed at this development stage.

## 10. Repository Structure

```text
EVIDENCEMIND/
│
├── README.md
├── .gitignore
│
├── EVIDENCEMIND Cyber Forensics Emblem.png
│
├── dataset/
│   │
│   ├── raw/
│   │   ├── caf/
│   │   ├── cdr/
│   │   ├── chats/
│   │   ├── emails/
│   │   ├── ipdr/
│   │   └── logs/
│   │
│   ├── splits/
│   │   ├── train/
│   │   ├── validation/
│   │   ├── test/
│   │   ├── cic_train_files.txt
│   │   ├── cic_validation_files.txt
│   │   └── cic_test_files.txt
│   │
│   ├── classification/
│   │   └── classification_examples.jsonl
│   │
│   ├── correlation/
│   │   └── correlation_examples.jsonl
│   │
│   ├── timeline/
│   │   └── timeline_examples.jsonl
│   │
│   ├── reasoning/
│   │   └── reasoning_examples.jsonl
│   │
│   ├── COMMON_SCHEMA.md
│   ├── DATASET_SOURCES.md
│   ├── SPLIT_STRATEGY.md
│   ├── VALIDATION_REPORT.md
│   └── PHASE2_REPORT.md
│
└── src/
    ├── generate_caf.py
    ├── generate_cdr.py
    ├── generate_chats.py
    ├── generate_emails.py
    ├── generate_ipdr.py
    ├── generate_logs.py
    ├── generate_classification.py
    ├── generate_correlation.py
    ├── generate_timeline.py
    ├── generate_reasoning.py
    ├── map_cic_schema.py
    ├── map_synthetic_schema.py
    ├── clean_cic_dataset.py
    ├── check_invalid_values.py
    ├── inspect_cic_labels.py
    ├── final_dataset_audit.py
    └── build_dataset_manifest.py
```

**Note:** The original and processed CIC-IDS-2017 files and large mapped JSONL files are excluded from the Git repository through `.gitignore`. They must be obtained or generated locally by following the dataset documentation.

## 11. Getting Started

### Prerequisites

- Python 3.10 or later.
- Git.
- Sufficient disk space for the CIC-IDS-2017 dataset and processed files.
- A Linux, WSL, or compatible Python environment.

### Clone the repository

```bash
git clone https://github.com/sdeepika-2606/EVIDENCEMIND.git
cd EVIDENCEMIND
```

### Inspect the project

```bash
find dataset src -maxdepth 3 -type f | sort
```

### Review the documentation

Start with:

1. `dataset/COMMON_SCHEMA.md`
2. `dataset/DATASET_SOURCES.md`
3. `dataset/SPLIT_STRATEGY.md`
4. `dataset/VALIDATION_REPORT.md`
5. `dataset/PHASE2_REPORT.md`

The repository currently provides the dataset engineering scripts and supporting documentation. A complete end-to-end application and inference interface are still under development.

## 12. Development Roadmap

| Development phase | Status |
|---|---|
| Project scope and objectives | Completed |
| Synthetic forensic dataset generation | Completed |
| CIC-IDS-2017 acquisition | Completed |
| Dataset inspection and preprocessing | Completed |
| Common evidence schema | Completed |
| Synthetic dataset splitting | Completed |
| CIC day-based split definition | Completed |
| Dataset validation documentation | Completed |
| Initial analytical example datasets | Prepared |
| Adaptive model fine-tuning | In progress |
| Model evaluation and benchmarking | Pending |
| Unified inference pipeline | Pending |
| Evidence upload and analysis interface | Pending |
| Timeline visualization | Planned |
| Cross-source correlation engine | Planned |
| Explainable investigation reports | Planned |
| End-to-end testing | Pending |
| Final deployment and release | Pending |

## 13. Limitations

The current project is experimental and has the following limitations:

- Synthetic datasets are fictional and do not represent actual investigations.
- Synthetic evidence sources are independently generated and are not yet fully cross-linked into unified investigation cases.
- CIC-IDS-2017 represents network-flow traffic rather than telecommunications IPDR.
- Initial classification, correlation, timeline, and reasoning examples are illustrative and are not a comprehensive ground-truth benchmark.
- The CIC day-based split is defined through file lists and requires a corresponding loader for model experiments.
- Final model quality and generalization have not yet been established.
- The full application and inference workflow are not yet implemented.

These limitations will be addressed and documented as development and evaluation progress.

## 14. Responsible Use and Ethics

EVIDENCEMIND is intended to assist digital forensic examination and research.

The project follows these principles:

- Preserve evidence provenance.
- Avoid fabricating missing information.
- Distinguish facts from hypotheses.
- Communicate uncertainty and limitations.
- Avoid unsupported identity attribution.
- Require human verification of analytical results.
- Do not interpret correlations as proof of causation.
- Do not independently determine criminal liability or legal guilt.

EVIDENCEMIND is not a replacement for forensic experts, legal procedures, or validated investigative tools.

## 15. References

1. Sharafaldin, I., Lashkari, A. H., and Ghorbani, A. A. (2018). *Toward Generating a New Intrusion Detection Dataset and Intrusion Traffic Characterization*. Proceedings of the International Conference on Information Systems Security and Privacy (ICISSP).

2. Canadian Institute for Cybersecurity. *CIC-IDS-2017 Dataset*.  
   https://www.unb.ca/cic/datasets/ids-2017.html

3. Qwen Team. *Qwen Model Family*.  
   https://github.com/QwenLM

4. Adaption Labs.  
   https://adaptionlabs.ai/

## 16. Project Information

**Project:** EVIDENCEMIND

**Theme:** Adaptive Intelligence

**Domain:** Artificial Intelligence | Cybersecurity | Digital Forensics

**Repository:**  
https://github.com/sdeepika-2606/EVIDENCEMIND

**Project Objective:**  
To explore how adaptive AI can assist digital forensic investigators in analyzing fragmented evidence, reconstructing event timelines, identifying potential relationships, and producing explainable, evidence-grounded insights.

---

<div align="center">

### EVIDENCEMIND

**Analyze. Correlate. Reconstruct. Investigate.**

*Turning fragmented digital evidence into structured investigative intelligence.*

</div>
