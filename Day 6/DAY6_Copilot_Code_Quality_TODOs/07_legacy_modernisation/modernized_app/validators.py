"""Reusable request validation helpers."""

from __future__ import annotations

import math
from typing import Any


class RequestValidationError(Exception):
    """Raised when a request body does not satisfy the API contract."""


def _validate_number(value: Any, error_message: str) -> int | float:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise RequestValidationError(error_message)
    if isinstance(value, float) and not math.isfinite(value):
        raise RequestValidationError(error_message)
    return value


def validate_create_account(data: Any) -> tuple[str, int | float]:
    """Validate and extract account creation fields."""
    if not isinstance(data, dict):
        raise RequestValidationError("Invalid request")
    if "name" not in data:
        raise RequestValidationError("Name required")
    if "balance" not in data:
        raise RequestValidationError("Balance required")

    name = data["name"]
    if not isinstance(name, str) or not name.strip():
        raise RequestValidationError("Name required")

    balance = _validate_number(data["balance"], "Invalid balance")
    if balance < 0:
        raise RequestValidationError("Invalid balance")

    return name, balance


def validate_deposit(data: Any) -> int | float:
    """Validate and extract a deposit amount."""
    if not isinstance(data, dict) or "amount" not in data:
        raise RequestValidationError("Invalid amount")

    amount = _validate_number(data["amount"], "Invalid amount")
    if amount <= 0:
        raise RequestValidationError("Invalid amount")

    return amount
