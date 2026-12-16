# EVIDENCEMIND – Model Comparison 001

## Test Setup
- Task: Digital forensic analysis of USB connection and subsequent file access.
- Evaluation: One qualitative test case.
- Live stack: `stack/qwen4-35b-a3b-1`
- Dataset: `digital_forensic_analysis (augmented)` – 21,631 rows, connected for RAG.

## Observations
- Both saved outputs distinguish verified observations from hypotheses.
- Both avoid unsupported claims of data exfiltration or malicious intent.
- The output labelled "baseline" was more detailed in this single test.
- This test does not establish that either model is generally superior.

## Adapter Deployment Status
- The trained LoRA adapter was exported successfully.
- The live stack shows the Qwen 4 35B A3B model and the connected RAG dataset.
- LoRA adapter attachment to the live stack could not be verified.
- Therefore, the two outputs cannot be treated as a controlled adapted-versus-baseline comparison.

## Conclusion
No measurable improvement from the trained adapter is claimed. The comparison is inconclusive because adapter deployment was not verified and only one qualitative test case was examined.

## Limitations
- Single qualitative test case.
- No statistically controlled A/B evaluation.
- Adapter attachment to the live inference stack remains unverified.
- Pilot evaluation results do not represent overall forensic accuracy.
