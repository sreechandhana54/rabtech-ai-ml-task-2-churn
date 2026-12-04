# Task 6 — Real-Time ML Inference REST API & Capstone

## Overview
A FastAPI REST service for customer-churn classification. It exposes a JSON `/predict` endpoint that returns a binary prediction and class probabilities, plus `/health` and interactive OpenAPI documentation.

**Model provenance:** The included serialized model is trained by `scripts/train_model.py` on generated synthetic data so the project runs independently. It is a capstone demonstration model, not the actual Task 4 champion trained on RabTech's supplied customer data. Replace `models/churn_pipeline.joblib` with the validated Task 4 champion pipeline only if its input schema and preprocessing match.

## Architecture
```text
JSON client
   |
   v
FastAPI + Pydantic input validation
   |
   v
Serialized scikit-learn Pipeline (.joblib)
   |-- numeric imputation + scaling
   |-- categorical imputation + one-hot encoding
   |-- Random Forest classifier
   |
   v
JSON response: label, prediction, confidence, class probabilities
```

## Input features
| Field | Type | Meaning |
|---|---|---|
| `tenure_months` | integer | Customer tenure in months |
| `support_tickets` | integer | Number of support tickets |
| `monthly_spend_inr` | number | Monthly spend in INR |
| `last_login_days` | integer | Days since last login |
| `plan_type` | string | Customer plan category |

Unknown JSON fields are rejected. Numeric values are range-validated.

## Run locally
Use Python 3.11 recommended.

```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python scripts/train_model.py
uvicorn app.main:app --reload
```

Open API docs: http://127.0.0.1:8000/docs

## API endpoints
### `GET /health`
Example response:
```json
{"status":"ok","model_loaded":true}
```

### `POST /predict`
Request:
```json
{
  "tenure_months": 18,
  "support_tickets": 2,
  "monthly_spend_inr": 799.0,
  "last_login_days": 12,
  "plan_type": "standard"
}
```

Response:
```json
{
  "prediction": 0,
  "label": "no_churn",
  "probability": 0.81,
  "class_probabilities": {
    "no_churn": 0.81,
    "churn": 0.19
  }
}
```
Values above are illustrative; actual output depends on the trained model.

## Run tests
```bash
pytest -q
```
Tests validate health status, successful prediction response schema, probability bounds and sum, missing fields, unexpected fields, and invalid numeric ranges.

## Docker
Build and run:
```bash
docker build -t rabtech-churn-api .
docker run --rm -p 8000:8000 rabtech-churn-api
```
Then open `http://localhost:8000/docs`.

## Model artifact
`models/churn_pipeline.joblib` is a serialized preprocessing + classifier pipeline. The training script can regenerate it:
```bash
python scripts/train_model.py
```

## Responsible-use note
This repository uses synthetic data to provide a reproducible working example. It does not establish production accuracy or fairness. Before deployment, train and evaluate on representative, consented/licensed data; validate feature definitions; monitor drift; secure the endpoint; and review false-positive/false-negative impact. Do not expose customer-identifying data in logs.
