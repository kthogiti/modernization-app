def sample_employee(email="john@example.com"):
    return {
        "name": "John Smith",
        "email": email,
        "salary": "75000.00",
        "department": "Engineering",
    }


def test_create_list_get_update_patch_delete(client):
    created = client.post("/api/v1/employees", json=sample_employee())
    assert created.status_code == 201
    employee_id = created.json()["id"]

    listed = client.get("/api/v1/employees")
    assert listed.status_code == 200
    assert len(listed.json()) == 1

    fetched = client.get(f"/api/v1/employees/{employee_id}")
    assert fetched.status_code == 200
    assert fetched.json()["email"] == "john@example.com"

    replaced = client.put(
        f"/api/v1/employees/{employee_id}",
        json={
            "name": "John Smith",
            "email": "john@example.com",
            "salary": "80000.00",
            "department": "Technology",
        },
    )
    assert replaced.status_code == 200
    assert replaced.json()["department"] == "Technology"

    patched = client.patch(
        f"/api/v1/employees/{employee_id}",
        json={"active": False},
    )
    assert patched.status_code == 200
    assert patched.json()["active"] is False

    deleted = client.delete(f"/api/v1/employees/{employee_id}")
    assert deleted.status_code == 204
    assert client.get(f"/api/v1/employees/{employee_id}").status_code == 404


def test_duplicate_email_returns_conflict(client):
    assert client.post("/api/v1/employees", json=sample_employee()).status_code == 201
    response = client.post("/api/v1/employees", json=sample_employee())
    assert response.status_code == 409
    assert response.json()["error"]["code"] == "DUPLICATE_EMAIL"


def test_invalid_payload_returns_validation_envelope(client):
    response = client.post(
        "/api/v1/employees",
        json={
            "name": "J",
            "email": "not-an-email",
            "salary": "-1",
            "department": "",
        },
    )
    assert response.status_code == 422
    assert response.json()["error"]["code"] == "VALIDATION_ERROR"


def test_unknown_employee_returns_not_found(client):
    response = client.get("/api/v1/employees/98765")
    assert response.status_code == 404
    assert response.json()["error"]["code"] == "EMPLOYEE_NOT_FOUND"
