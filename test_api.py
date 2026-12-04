from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_health_endpoint_returns_200():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"

def test_predict_schema_and_probabilities():
    payload = {
        "tenure_months": 18,
        "support_tickets": 2,
        "monthly_spend_inr": 799.0,
        "last_login_days": 12,
        "plan_type": "standard",
    }
    response = client.post("/predict", json=payload)
    assert response.status_code == 200
    body = response.json()
    assert body["prediction"] in [0, 1]
    assert body["label"] in ["churn", "no_churn"]
    assert 0.0 <= body["probability"] <= 1.0
    probs = body["class_probabilities"]
    assert set(probs) == {"no_churn", "churn"}
    assert all(0.0 <= p <= 1.0 for p in probs.values())
    assert abs(sum(probs.values()) - 1.0) < 1e-5

def test_missing_feature_returns_422():
    payload = {"tenure_months": 18, "plan_type": "standard"}
    response = client.post("/predict", json=payload)
    assert response.status_code == 422

def test_extra_feature_is_rejected():
    payload = {
        "tenure_months": 18, "support_tickets": 2, "monthly_spend_inr": 799.0,
        "last_login_days": 12, "plan_type": "standard", "unexpected": "value"
    }
    response = client.post("/predict", json=payload)
    assert response.status_code == 422

def test_invalid_numeric_range_returns_422():
    payload = {
        "tenure_months": -1, "support_tickets": 2, "monthly_spend_inr": 799.0,
        "last_login_days": 12, "plan_type": "standard"
    }
    response = client.post("/predict", json=payload)
    assert response.status_code == 422
