from fastapi.testclient import TestClient
from src.main import app

client = TestClient(app)


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}


def test_create_payment():
    response = client.post("/payments", json={
        "reference": "P-100", "amount": "100.00", "payment_type": "domestic"
    })
    assert response.status_code == 201
    assert response.json()["status"] == "ACCEPTED"
    assert response.json()["fee"] == "1.00"


def test_reject_invalid_payment_type():
    response = client.post("/payments", json={
        "reference": "P-101", "amount": "100.00", "payment_type": "unknown"
    })
    assert response.status_code == 422
