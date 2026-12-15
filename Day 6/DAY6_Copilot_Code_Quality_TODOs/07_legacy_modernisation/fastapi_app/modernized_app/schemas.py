"""Pydantic request and response schemas."""

from __future__ import annotations

import math
from typing import Any

from pydantic import BaseModel, ConfigDict, field_validator


def _validate_number(value: Any) -> int | float:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError
    if isinstance(value, float) and not math.isfinite(value):
        raise ValueError
    return value


class AccountCreate(BaseModel):
    """Request body for account creation."""

    model_config = ConfigDict(extra="ignore")

    name: str
    balance: int | float

    @field_validator("name", mode="before")
    @classmethod
    def validate_name(cls, value: Any) -> str:
        if not isinstance(value, str) or not value.strip():
            raise ValueError
        return value

    @field_validator("balance", mode="before")
    @classmethod
    def validate_balance(cls, value: Any) -> int | float:
        number = _validate_number(value)
        if number < 0:
            raise ValueError
        return number


class Deposit(BaseModel):
    """Request body for a deposit."""

    model_config = ConfigDict(extra="ignore")

    amount: int | float

    @field_validator("amount", mode="before")
    @classmethod
    def validate_amount(cls, value: Any) -> int | float:
        number = _validate_number(value)
        if number <= 0:
            raise ValueError
        return number


class Account(BaseModel):
    """Account response body."""

    id: int
    name: str
    balance: int | float
