from fastapi.testclient import TestClient
from src.api import app

client = TestClient(app)

def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}

def test_predict():
    payload = {
        "ca_total": 10000,
        "nb_commandes": 200
    }
    response = client.post("/predict", json=payload)
    assert response.status_code == 200
    assert "prediction_ca_jour_suivant" in response.json()
