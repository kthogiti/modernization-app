from fastapi.testclient import TestClient
from src.main import app

client = TestClient(app)


def test_openapi_contains_routes():
    schema = client.get("/openapi.json").json()
    assert "/health" in schema["paths"]
    assert "/payments" in schema["paths"]
    assert "post" in schema["paths"]["/payments"]


def test_payment_response_contract():
    response = client.post("/payments", json={
        "reference": "PAY-1", "amount": "1000.00", "payment_type": "international"
    })
    assert response.status_code == 201
    assert set(response.json()) == {"reference", "amount", "payment_type", "fee", "status"}
    assert response.json()["fee"] == "25.00"


def test_validation_error():
    response = client.post("/payments", json={
        "reference": "", "amount": "-5", "payment_type": "other"
    })
    assert response.status_code == 422
