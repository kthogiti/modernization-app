"""Regression tests for the modernized account API."""

from __future__ import annotations

import pytest
from flask import Flask
from flask.testing import FlaskClient

from modernized_app import create_app


@pytest.fixture
def app() -> Flask:
    app = create_app({"TESTING": True})
    app.extensions["account_store"].reset()
    return app


@pytest.fixture
def client(app: Flask) -> FlaskClient:
    return app.test_client()


def test_debug_is_disabled_by_default() -> None:
    app = create_app()
    assert app.debug is False


def test_get_accounts_returns_initial_accounts(client: FlaskClient) -> None:
    response = client.get("/accounts")

    assert response.status_code == 200
    assert response.get_json() == [
        {"id": 101, "name": "John", "balance": 50000},
        {"id": 102, "name": "David", "balance": 25000},
    ]


def test_get_account_returns_account(client: FlaskClient) -> None:
    response = client.get("/accounts/101")

    assert response.status_code == 200
    assert response.get_json() == {"id": 101, "name": "John", "balance": 50000}


def test_get_account_not_found(client: FlaskClient) -> None:
    response = client.get("/accounts/999")

    assert response.status_code == 404
    assert response.get_json() == {"error": "Account not found"}


def test_create_account_preserves_contract(client: FlaskClient) -> None:
    response = client.post("/accounts", json={"name": "Ada", "balance": 100})

    assert response.status_code == 201
    assert response.get_json() == {"id": 103, "name": "Ada", "balance": 100}


@pytest.mark.parametrize(
    ("payload", "message"),
    [
        ({}, "Name required"),
        ({"name": "Ada"}, "Balance required"),
        ({"name": "", "balance": 100}, "Name required"),
        ({"name": 123, "balance": 100}, "Name required"),
        ({"name": "Ada", "balance": True}, "Invalid balance"),
        ({"name": "Ada", "balance": "100"}, "Invalid balance"),
        ({"name": "Ada", "balance": -1}, "Invalid balance"),
        ({"name": "Ada", "balance": float("nan")}, "Invalid balance"),
        ({"name": "Ada", "balance": float("inf")}, "Invalid balance"),
    ],
)
def test_create_account_rejects_invalid_data(
    client: FlaskClient,
    payload: object,
    message: str,
) -> None:
    response = client.post("/accounts", json=payload)

    assert response.status_code == 400
    assert response.get_json() == {"error": message}


@pytest.mark.parametrize(
    "request_kwargs",
    [
        {},
        {"data": "{}", "content_type": "text/plain"},
        {"data": "{", "content_type": "application/json"},
    ],
)
def test_create_account_handles_missing_or_malformed_json(
    client: FlaskClient,
    request_kwargs: dict[str, object],
) -> None:
    response = client.post("/accounts", **request_kwargs)

    assert response.status_code == 400
    assert response.get_json() == {"error": "Invalid request"}


@pytest.mark.parametrize(
    "amount",
    [True, "10", 0, -1, float("nan"), float("inf")],
)
def test_deposit_rejects_invalid_amount(
    client: FlaskClient,
    amount: object,
) -> None:
    response = client.post("/accounts/101/deposit", json={"amount": amount})

    assert response.status_code == 400
    assert response.get_json() == {"error": "Invalid amount"}


def test_deposit_handles_missing_or_malformed_json(client: FlaskClient) -> None:
    missing = client.post("/accounts/101/deposit")
    missing_field = client.post("/accounts/101/deposit", json={})
    malformed = client.post(
        "/accounts/101/deposit",
        data="{",
        content_type="application/json",
    )

    assert missing.status_code == 400
    assert missing.get_json() == {"error": "Invalid amount"}
    assert missing_field.status_code == 400
    assert missing_field.get_json() == {"error": "Invalid amount"}
    assert malformed.status_code == 400
    assert malformed.get_json() == {"error": "Invalid amount"}


def test_deposit_preserves_contract_and_unknown_account_error(
    client: FlaskClient,
) -> None:
    response = client.post("/accounts/101/deposit", json={"amount": 25})
    missing = client.post("/accounts/999/deposit", json={"amount": 25})

    assert response.status_code == 200
    assert response.get_json() == {"id": 101, "name": "John", "balance": 50025}
    assert missing.status_code == 404
    assert missing.get_json() == {"error": "Account not found"}


def test_account_state_is_resettable(app: Flask) -> None:
    client = app.test_client()
    client.post("/accounts/101/deposit", json={"amount": 25})
    app.extensions["account_store"].reset()

    response = client.get("/accounts/101")

    assert response.get_json() == {"id": 101, "name": "John", "balance": 50000}
