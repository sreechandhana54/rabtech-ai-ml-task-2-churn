# Task 2 — ML Problem-Framing Memo
## Responsible Customer Churn Prediction

### 1. Decision to support
A customer-support/retention team must decide which customers should receive a voluntary check-in or support offer because they may stop using the service.

### 2. Is machine learning justified?
Potentially, if the organization has enough representative historical records and the model improves on a simple transparent rule. The supplied training CSV contains only 12 records (5 churned, 7 not churned), so it is **not sufficient to establish a reliable production model**. It is suitable only for a learning demonstration and baseline workflow.

### 3. Target and observation
- **Target:** `churned` (1 = churned, 0 = not churned; inferred from the supplied column values and task context).
- **Unit of observation:** one customer row.
- **Features supplied:** tenure months, support tickets, monthly spend in INR, days since last login, and plan type.
- **Customer identifier:** `customer_id`; exclude it from model features because it identifies the record and is not a meaningful behavior signal.

### 4. Action window
The task brief does not specify a prediction horizon. For this educational framing, propose a 30-day retention/support review window, subject to confirmation against the actual business definition and label-generation process.

### 5. Non-ML baseline
Use a simple, explainable rule for demonstration: flag a customer for a human check-in when `last_login_days >= 14` OR `support_tickets >= 4`. This rule is illustrative, not a validated business policy. Compare its predictions with the same test split as the ML baseline.

### 6. Metrics and error costs
Report accuracy, precision, recall, F1, and confusion matrix. Recall matters because a false negative may miss a customer who needs support. Precision also matters because false positives may cause unnecessary contact or discounts. Select the operating threshold only after stakeholders define the relative costs and acceptable contact volume.

### 7. Safe use and decision
The output may support a respectful, optional customer-support check-in. It must not automatically cancel service, change pricing, deny benefits, or make other consequential decisions. A human reviews every flagged case. Given the tiny sample, do not deploy or claim predictive performance; collect a larger, documented, representative dataset and validate on a time-based holdout before any real use.
