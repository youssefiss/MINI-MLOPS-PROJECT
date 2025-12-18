from fastapi import FastAPI
import joblib
import pandas as pd
from datetime import datetime
from pathlib import Path

MODEL_PATH = "models/model_latest.pkl"
LOG_PATH = Path("data/predictions_log.csv")

app = FastAPI()
model = joblib.load(MODEL_PATH)

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/predict")
def predict(features: dict):
    df = pd.DataFrame([features])
    prediction = model.predict(df)[0]

    log_df = pd.DataFrame([{
        "datetime": datetime.now(),
        "ca_total": features["ca_total"],
        "nb_commandes": features["nb_commandes"],
        "prediction": prediction
    }])

    log_df.to_csv(
        LOG_PATH,
        mode="a",
        header=not LOG_PATH.exists(),
        index=False
    )

    return {
        "prediction_ca_jour_suivant": prediction,
        "inputs": features
    }
