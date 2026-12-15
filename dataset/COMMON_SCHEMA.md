# EVIDENCEMIND — Common Evidence Schema

Every evidence record should support the following fields:

| Field | Description |
|---|---|
| case_id | Investigation reference |
| evidence_id | Unique evidence reference |
| evidence_type | CDR, IPDR, CAF, CHAT, EMAIL, LOG or NETWORK |
| source | synthetic or real |
| timestamp | Event timestamp, if available |
| entity_id | Associated person, device or account reference |
| event_type | Type of recorded activity |
| description | Evidence description |
| attributes | Original evidence-specific fields |
| classification | Predicted or verified category |
| confidence | Model confidence, if available |
| provenance | Original file and record reference |

## Important Rules
- Preserve original evidence values.
- Never invent missing timestamps or identities.
- Keep synthetic and real evidence distinguishable.
- Preserve source-file and record references.
- Treat model predictions as investigative leads, not verified facts.
