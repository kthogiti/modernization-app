from fastapi.testclient import TestClient
from src.main import app

client = TestClient(app)


def test_health():
    assert client.get("/health").json() == {"status": "healthy"}


def test_payment():
    response = client.post("/payments", json={
        "reference": "P-1", "amount": "100", "payment_type": "domestic"
    })
    assert response.status_code == 200
    assert response.json()["fee"] == "1.00"
