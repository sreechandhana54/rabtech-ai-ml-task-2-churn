"""Model loading and prediction helpers."""
from pathlib import Path
import joblib
import pandas as pd

MODEL_PATH = Path(__file__).resolve().parent.parent / "models" / "churn_pipeline.joblib"

FEATURES = [
    "tenure_months",
    "support_tickets",
    "monthly_spend_inr",
    "last_login_days",
    "plan_type",
]

def load_model():
    if not MODEL_PATH.exists():
        raise FileNotFoundError(
            f"Model file not found at {MODEL_PATH}. Run `python scripts/train_model.py` first."
        )
    return joblib.load(MODEL_PATH)

def predict_one(model, payload: dict) -> dict:
    row = pd.DataFrame([{key: payload[key] for key in FEATURES}])
    pred = int(model.predict(row)[0])
    probs = model.predict_proba(row)[0]
    classes = list(model.classes_)
    probability_by_class = {str(int(cls)): float(prob) for cls, prob in zip(classes, probs)}
    return {
        "prediction": pred,
        "label": "churn" if pred == 1 else "no_churn",
        "probability": float(max(probs)),
        "class_probabilities": {
            "no_churn": probability_by_class.get("0", 0.0),
            "churn": probability_by_class.get("1", 0.0),
        },
    }
