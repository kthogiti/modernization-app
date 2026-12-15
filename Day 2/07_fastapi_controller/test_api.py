from fastapi.testclient import TestClient
from main import app, employees

client = TestClient(app)


def setup_function():
    employees.clear()


def test_create_and_get_employee():
    response = client.post("/employees", json={
        "name": "John Smith",
        "email": "john@example.com",
        "salary": "75000.00",
        "department": "Engineering",
    })
    assert response.status_code == 201
    employee_id = response.json()["id"]
    assert client.get(f"/employees/{employee_id}").status_code == 200


def test_validation_error_envelope():
    response = client.post("/employees", json={
        "name": "J",
        "email": "not-an-email",
        "salary": -1,
        "department": "Engineering",
    })
    assert response.status_code == 422
    assert response.json()["success"] is False


def test_not_found_error_envelope():
    response = client.get("/employees/999")
    assert response.status_code == 404
    assert response.json()["error"]["code"] == "EMPLOYEE_NOT_FOUND"
