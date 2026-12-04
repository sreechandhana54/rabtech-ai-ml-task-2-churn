# Risk Register — Customer Churn Baseline

| Risk | Possible harm | Control / mitigation | Stop or rollback trigger |
|---|---|---|---|
| Tiny or unrepresentative sample | Misleading predictions and poor generalization | Treat 12-row CSV as demo only; obtain larger representative data | No deployment until validation data is sufficient |
| Incorrect churn label or horizon | Wrong target and misleading model | Confirm label definition, observation date, and prediction horizon with data owner | Label definition cannot be verified |
| Data leakage | Overoptimistic test results | Remove ID; split before fitting; use scikit-learn pipeline; audit feature timestamps | Any feature uses information unavailable at prediction time |
| False positive | Unwanted contact or unnecessary discount | Use respectful, optional check-in; monitor precision and contact volume | Complaints or contact volume exceed approved limit |
| False negative | Customer needing help is not identified | Monitor recall; retain ordinary support access for everyone | Missed-risk rate exceeds agreed threshold |
| Bias / proxy effects | Unequal treatment of customer groups | Review lawful, relevant group performance when data and permissions permit; avoid sensitive decisions | Material unexplained disparity |
| Privacy / unauthorized use | Exposure or misuse of customer information | Minimize data, restrict access, remove IDs from features, confirm consent/legal basis | Permission or data provenance is unclear for real use |
| Automation overreach | Customer penalized based on a score | Human review; model only prioritizes support | Any automated adverse action |
| Drift / changing behavior | Performance declines over time | Monitor input and outcome distributions; periodically revalidate | Metrics or data definitions drift materially |
| Model failure | Incorrect or unavailable predictions | Keep manual/rule-based fallback; document rollback | API/model errors or unsafe outputs |
