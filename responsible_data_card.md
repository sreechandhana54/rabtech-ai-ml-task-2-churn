# Responsible Data Card — Customer Churn Training Dataset

## Dataset identity
- File: `customer-churn-training.csv`
- Rows and columns: 12 rows × 7 columns (inspected locally)
- Target: `churned` (0/1)
- Class counts in this file: 7 records labeled 0; 5 records labeled 1
- Missing values in the inspected CSV: none
- Duplicate rows / duplicate customer IDs in this file: none detected

## Provenance and collection
The file was downloaded from the RabTech Academy starter-files link supplied in the internship task. The dataset's original collector, collection method, time period, and data-generation process are **not specified in the file itself**. Do not assume it represents real customers.

## Consent and permissions
Consent, legal basis, and permission for any real-world reuse are **not specified in the supplied file**. Treat this as a training/demo dataset only unless the data owner provides written clarification.

## Fields
| Field | Description based on name/type | Use |
|---|---|---|
| customer_id | Customer-like identifier | Exclude from predictive features |
| tenure_months | Tenure in months | Candidate feature |
| support_tickets | Number of support tickets | Candidate feature |
| monthly_spend_inr | Monthly spend in INR | Candidate feature; check business appropriateness |
| last_login_days | Days since last login | Candidate feature |
| plan_type | Categorical plan label | Candidate feature |
| churned | Binary outcome 0/1 | Target; confirm exact label definition with provider |

## Sensitive attributes and privacy
No explicit sensitive attribute is evident from the listed columns. However, customer IDs are identifiers and should not be exposed unnecessarily. The dataset does not establish whether other protected or proxy attributes were omitted.

## Missingness and quality
No missing cells or duplicate IDs were found in this supplied copy. Twelve rows are too few to characterize data quality or population coverage. Validate ranges, label quality, and representativeness on a larger dataset.

## Leakage risks
- Exclude `customer_id`.
- Confirm every feature is measured before the churn prediction date.
- Confirm `churned` was not derived from future information that is also included as a feature.
- Fit imputation, encoding, and scaling only on training data using a pipeline.

## Intended use
Educational baseline and task demonstration; potentially to prioritize a human-reviewed, voluntary support contact after proper validation.

## Prohibited / out-of-scope use
Do not automatically deny service, change prices, withdraw benefits, or penalize a customer based on this score. Do not deploy this model from this tiny sample.

## Limitations
Very small sample (12 rows), unclear provenance/consent/label horizon, no documented sampling strategy, and no evidence of representativeness. Metrics from this dataset will be unstable and must not be generalized.

## Monitoring, human review, rollback
- Human reviews every suggested contact.
- Monitor precision/recall, calibration, subgroup behavior where lawful and appropriate, and customer complaints.
- Pause use if data definitions change, performance degrades, or unfair/harmful outcomes are observed.
- Revert to the transparent baseline/manual process while investigating.
