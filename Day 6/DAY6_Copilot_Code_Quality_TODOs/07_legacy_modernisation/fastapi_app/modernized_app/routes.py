"""HTTP routes for the FastAPI account API."""

from __future__ import annotations

import json
from typing import Any

from fastapi import APIRouter, Request
from fastapi.responses import JSONResponse
from pydantic import ValidationError

from .schemas import Account, AccountCreate, Deposit
from .services import AccountNotFoundError, AccountService


def _validation_message(
    error: ValidationError,
    field_messages: tuple[tuple[str, str, str], ...],
) -> str:
    errors = error.errors()
    for field, missing_message, invalid_message in field_messages:
        for item in errors:
            if item["loc"] and item["loc"][0] == field:
                if item["type"] == "missing":
                    return missing_message
                return invalid_message
    return "Invalid request"


async def _parse_json(request: Request, error_message: str) -> Any:
    content_type = request.headers.get("content-type", "")
    media_type = content_type.partition(";")[0].strip().lower()
    if media_type != "application/json" and not media_type.endswith("+json"):
        raise ValueError(error_message)

    try:
        return await request.json()
    except (json.JSONDecodeError, UnicodeDecodeError):
        raise ValueError(error_message) from None


def create_accounts_router(service: AccountService) -> APIRouter:
    """Create an account router bound to an account service."""
    router = APIRouter()

    @router.get("/accounts")
    async def get_accounts() -> JSONResponse:
        """Return all accounts."""
        return JSONResponse(content=service.get_accounts())

    @router.post("/accounts", status_code=201)
    async def create_account(request: Request) -> JSONResponse:
        """Create an account from a validated JSON request."""
        try:
            data = await _parse_json(request, "Invalid request")
            payload = AccountCreate.model_validate(data)
        except ValidationError as error:
            message = _validation_message(
                error,
                (
                    ("name", "Name required", "Name required"),
                    ("balance", "Balance required", "Invalid balance"),
                ),
            )
            return JSONResponse(status_code=400, content={"error": message})
        except ValueError:
            return JSONResponse(
                status_code=400,
                content={"error": "Invalid request"},
            )

        account = service.create_account(payload.name, payload.balance)
        return JSONResponse(status_code=201, content=Account(**account).model_dump())

    @router.get("/accounts/{account_id}")
    async def get_account(account_id: int) -> JSONResponse:
        """Return one account."""
        try:
            account = service.get_account(account_id)
        except AccountNotFoundError:
            return JSONResponse(
                status_code=404,
                content={"error": "Account not found"},
            )
        return JSONResponse(content=Account(**account).model_dump())

    @router.post("/accounts/{account_id}/deposit")
    async def deposit(account_id: int, request: Request) -> JSONResponse:
        """Add a validated deposit amount to an account."""
        try:
            data = await _parse_json(request, "Invalid amount")
            payload = Deposit.model_validate(data)
        except ValidationError:
            return JSONResponse(
                status_code=400,
                content={"error": "Invalid amount"},
            )
        except ValueError:
            return JSONResponse(
                status_code=400,
                content={"error": "Invalid amount"},
            )

        try:
            account = service.deposit(account_id, payload.amount)
        except AccountNotFoundError:
            return JSONResponse(
                status_code=404,
                content={"error": "Account not found"},
            )
        return JSONResponse(content=Account(**account).model_dump())

    return router
