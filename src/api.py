from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import pandas as pd
from datetime import datetime
from pathlib import Path   # ← IMPORTANT !!

MODEL_PATH = "models/model_latest.pkl"
LOG_PATH = "data/predictions_log.csv"

app = FastAPI()
model = joblib.load(MODEL_PATH)

# Modèle Pydantic (évite les erreurs 422)
class Features(BaseModel):
    ca_total: float
    nb_commandes: int

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/predict")
def predict(features: Features):
    # Convertir en DataFrame
    df = pd.DataFrame([features.dict()])
    prediction = model.predict(df)[0]

    # Log
    log_df = pd.DataFrame([{
        "datetime": datetime.now(),
        "ca_total": features.ca_total,
        "nb_commandes": features.nb_commandes,
        "prediction": prediction
    }])

    log_df.to_csv(LOG_PATH, mode="a", header=not Path(LOG_PATH).exists(), index=False)

    return {
        "prediction_ca_jour_suivant": prediction,
        "inputs": features.dict()
    }
