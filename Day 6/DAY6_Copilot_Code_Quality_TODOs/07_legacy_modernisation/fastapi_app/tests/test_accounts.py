"""Regression tests for the FastAPI account API."""

from __future__ import annotations

import asyncio
import json
import math
from typing import Any

import pytest
from fastapi import FastAPI
from httpx import ASGITransport, AsyncClient, Response

from modernized_app import create_app


class ASGIClient:
    """Synchronous wrapper for HTTPX's asynchronous ASGI transport."""

    def __init__(self, app: FastAPI) -> None:
        self._app = app

    def request(self, method: str, path: str, **kwargs: Any) -> Response:
        async def send() -> Response:
            transport = ASGITransport(app=self._app)
            async with AsyncClient(
                transport=transport,
                base_url="http://test",
            ) as client:
                return await client.request(method, path, **kwargs)

        return asyncio.run(send())

    def get(self, path: str, **kwargs: Any) -> Response:
        return self.request("GET", path, **kwargs)

    def post(self, path: str, **kwargs: Any) -> Response:
        return self.request("POST", path, **kwargs)


@pytest.fixture
def app() -> FastAPI:
    application = create_app({"TESTING": True})
    application.state.account_store.reset()
    return application


@pytest.fixture
def client(app: FastAPI) -> ASGIClient:
    return ASGIClient(app)


def test_debug_is_disabled_by_default() -> None:
    assert create_app().debug is False


def test_get_accounts_returns_initial_accounts(client: ASGIClient) -> None:
    response = client.get("/accounts")

    assert response.status_code == 200
    assert response.json() == [
        {"id": 101, "name": "John", "balance": 50000},
        {"id": 102, "name": "David", "balance": 25000},
    ]


def test_get_account_returns_account(client: ASGIClient) -> None:
    response = client.get("/accounts/101")

    assert response.status_code == 200
    assert response.json() == {"id": 101, "name": "John", "balance": 50000}


def test_get_account_not_found(client: ASGIClient) -> None:
    response = client.get("/accounts/999")

    assert response.status_code == 404
    assert response.json() == {"error": "Account not found"}


def test_create_account_preserves_contract(client: ASGIClient) -> None:
    response = client.post("/accounts", json={"name": "Ada", "balance": 100})

    assert response.status_code == 201
    assert response.json() == {"id": 103, "name": "Ada", "balance": 100}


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
    client: ASGIClient,
    payload: object,
    message: str,
) -> None:
    assert isinstance(payload, dict)
    balance = payload.get("balance")
    if isinstance(balance, float) and not math.isfinite(balance):
        response = client.post(
            "/accounts",
            content=json.dumps(payload),
            headers={"content-type": "application/json"},
        )
    else:
        response = client.post("/accounts", json=payload)

    assert response.status_code == 400
    assert response.json() == {"error": message}


@pytest.mark.parametrize(
    ("content", "content_type"),
    [
        ("", None),
        ("{}", "text/plain"),
        ("{", "application/json"),
    ],
)
def test_create_account_handles_missing_or_malformed_json(
    client: ASGIClient,
    content: str,
    content_type: str | None,
) -> None:
    headers = {} if content_type is None else {"content-type": content_type}
    response = client.post("/accounts", content=content, headers=headers)

    assert response.status_code == 400
    assert response.json() == {"error": "Invalid request"}


@pytest.mark.parametrize(
    "amount",
    [True, "10", 0, -1, float("nan"), float("inf")],
)
def test_deposit_rejects_invalid_amount(
    client: ASGIClient,
    amount: object,
) -> None:
    if isinstance(amount, float) and not math.isfinite(amount):
        response = client.post(
            "/accounts/101/deposit",
            content=json.dumps({"amount": amount}),
            headers={"content-type": "application/json"},
        )
    else:
        response = client.post("/accounts/101/deposit", json={"amount": amount})

    assert response.status_code == 400
    assert response.json() == {"error": "Invalid amount"}


def test_deposit_handles_missing_or_malformed_json(client: ASGIClient) -> None:
    missing = client.post("/accounts/101/deposit")
    missing_field = client.post("/accounts/101/deposit", json={})
    malformed = client.post(
        "/accounts/101/deposit",
        content="{",
        headers={"content-type": "application/json"},
    )

    assert missing.status_code == 400
    assert missing.json() == {"error": "Invalid amount"}
    assert missing_field.status_code == 400
    assert missing_field.json() == {"error": "Invalid amount"}
    assert malformed.status_code == 400
    assert malformed.json() == {"error": "Invalid amount"}


def test_deposit_preserves_contract_and_unknown_account_error(
    client: ASGIClient,
) -> None:
    response = client.post("/accounts/101/deposit", json={"amount": 25})
    missing = client.post("/accounts/999/deposit", json={"amount": 25})

    assert response.status_code == 200
    assert response.json() == {"id": 101, "name": "John", "balance": 50025}
    assert missing.status_code == 404
    assert missing.json() == {"error": "Account not found"}


def test_account_state_is_resettable(app: FastAPI) -> None:
    client = ASGIClient(app)
    client.post("/accounts/101/deposit", json={"amount": 25})
    app.state.account_store.reset()

    response = client.get("/accounts/101")

    assert response.json() == {"id": 101, "name": "John", "balance": 50000}
