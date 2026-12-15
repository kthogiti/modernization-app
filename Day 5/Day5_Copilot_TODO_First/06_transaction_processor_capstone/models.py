"""Starter: transaction data contract."""

from pydantic import BaseModel, Field, field_validator


class Transaction(BaseModel):
    # TODO 1: Define transaction_id, account_id, amount, currency and status.
    # Require non-empty identifiers, amount > 0, three-letter currency,
    # and status in COMPLETED, PENDING or FAILED.
    # Normalize currency and status to uppercase using validators.
    ...
