import joblib
import pandas as pd
from fastapi import FastAPI, HTTPException
from prometheus_client import Counter, make_asgi_app
from pydantic import BaseModel

model = joblib.load("model/fraud_model.joblib")
app = FastAPI(title="Fraud Detection API")
predictions = Counter("fraud_predictions", "Predictions made", ["result"])
app.mount("/metrics", make_asgi_app())

class Transaction(BaseModel):
    features: dict[str, float]

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/predict")
def predict(t: Transaction):
    names = list(model.feature_names_in_)
    missing = [n for n in names if n not in t.features]
    if missing:
        raise HTTPException(422, f"Missing features: {missing}")
    row = pd.DataFrame([t.features])[names]
    prob = float(model.predict_proba(row)[0, 1])
    result = "Fraudulent" if prob >= 0.5 else "Legitimate"
    predictions.labels(result=result).inc()
    return {"prediction": result, "fraud_probability": round(prob, 4)}