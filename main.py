"""FastAPI inference service."""
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field, ConfigDict
from app.model import load_model, predict_one

app = FastAPI(
    title="RabTech Customer Churn Prediction API",
    description="REST inference API for a demonstration customer-churn classification model.",
    version="1.0.0",
)
model = None

class CustomerFeatures(BaseModel):
    model_config = ConfigDict(extra="forbid")
    tenure_months: int = Field(ge=0, le=600, examples=[18])
    support_tickets: int = Field(ge=0, le=1000, examples=[2])
    monthly_spend_inr: float = Field(ge=0, le=1_000_000, examples=[799.0])
    last_login_days: int = Field(ge=0, le=3650, examples=[12])
    plan_type: str = Field(min_length=1, max_length=40, examples=["standard"])

@app.on_event("startup")
def startup_event():
    global model
    try:
        model = load_model()
    except FileNotFoundError:
        # Allows API docs/health to start; /predict reports the actionable error.
        model = None

@app.get("/health", tags=["System"])
def health():
    return {"status": "ok", "model_loaded": model is not None}

@app.post("/predict", tags=["Inference"])
def predict(payload: CustomerFeatures):
    global model
    if model is None:
        try:
            model = load_model()
        except FileNotFoundError:
            raise HTTPException(
                status_code=503,
                detail="Model is not available. Run python scripts/train_model.py first.",
            )
    try:
        return predict_one(model, payload.model_dump())
    except Exception as exc:
        raise HTTPException(status_code=500, detail="Prediction failed.") from exc
