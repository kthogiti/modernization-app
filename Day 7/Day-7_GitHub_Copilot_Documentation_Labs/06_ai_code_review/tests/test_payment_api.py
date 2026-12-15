from fastapi.testclient import TestClient
from src.payment_api import app

client = TestClient(app)


def test_domestic_payment():
    response = client.post("/payments", json={
        "reference": "PAY-1", "amount": 100, "payment_type": "domestic"
    })
    assert response.status_code == 200
    assert response.json()["fee"] == 1.0


def test_negative_amount_should_be_rejected():
    response = client.post("/payments", json={
        "reference": "PAY-2", "amount": -100, "payment_type": "domestic"
    })
    assert response.status_code == 422


def test_unknown_type_should_be_rejected():
    response = client.post("/payments", json={
        "reference": "PAY-3", "amount": 100, "payment_type": "crypto"
    })
    assert response.status_code == 422
