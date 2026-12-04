"""Train and serialize a reproducible demonstration churn pipeline."""
from pathlib import Path
import sys
import joblib
import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.impute import SimpleImputer
from sklearn.ensemble import RandomForestClassifier

ROOT = Path(__file__).resolve().parents[1]
MODEL_DIR = ROOT / "models"
MODEL_DIR.mkdir(exist_ok=True)

# Fixed synthetic training sample, created only for a self-contained capstone.
rng = np.random.default_rng(2026)
n = 1200
tenure = rng.integers(0, 72, n)
tickets = rng.poisson(2.0, n)
spend = np.clip(rng.normal(850, 300, n), 100, 3000)
last_login = rng.integers(0, 90, n)
plan = rng.choice(["basic", "standard", "premium"], n, p=[0.35, 0.45, 0.20])
logit = -1.6 - 0.025 * tenure + 0.30 * tickets + 0.018 * last_login
logit += np.where(plan == "basic", 0.55, np.where(plan == "premium", -0.35, 0.0))
prob = 1 / (1 + np.exp(-logit))
y = rng.binomial(1, prob)
X = pd.DataFrame({
    "tenure_months": tenure,
    "support_tickets": tickets,
    "monthly_spend_inr": spend,
    "last_login_days": last_login,
    "plan_type": plan,
})
numeric = ["tenure_months", "support_tickets", "monthly_spend_inr", "last_login_days"]
categorical = ["plan_type"]
prep = ColumnTransformer([
    ("num", Pipeline([("imputer", SimpleImputer(strategy="median")),
                      ("scaler", StandardScaler())]), numeric),
    ("cat", Pipeline([("imputer", SimpleImputer(strategy="most_frequent")),
                      ("onehot", OneHotEncoder(handle_unknown="ignore"))]), categorical),
])
pipeline = Pipeline([
    ("preprocessing", prep),
    ("classifier", RandomForestClassifier(n_estimators=160, max_depth=8,
                                         class_weight="balanced", random_state=2026)),
])
pipeline.fit(X, y)
joblib.dump(pipeline, MODEL_DIR / "churn_pipeline.joblib")
print(f"Saved demonstration model to {MODEL_DIR / 'churn_pipeline.joblib'}")
