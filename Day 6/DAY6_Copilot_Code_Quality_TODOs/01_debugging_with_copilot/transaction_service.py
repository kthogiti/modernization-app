# INTENTIONAL STARTER CODE – contains defects for the debugging exercise.
# Do not replace this file manually before running the Copilot prompts.

import math
from collections.abc import Mapping
from numbers import Real
from typing import Any


def calculate_fee(amount: Real, customer_type: str) -> float:
    """Calculate a transaction fee for a valid amount and customer type."""
    if isinstance(amount, bool) or not isinstance(amount, Real):
        raise ValueError("amount must be numeric")
    if not math.isfinite(float(amount)):
        raise ValueError("amount must be finite")
    if amount <= 0:
        raise ValueError("amount must be greater than zero")
    if customer_type not in {"REGULAR", "PREMIUM"}:
        raise ValueError("customer_type must be REGULAR or PREMIUM")

    # The existing strict boundaries are treated as exclusive:
    # <= 50,000 is 5%; <= 100,000 is 2%; > 100,000 is 1%.
    if amount <= 50000:
        fee = float(amount) * 0.05
    elif amount <= 100000:
        fee = float(amount) * 0.02
    else:
        fee = float(amount) * 0.01

    if customer_type == "PREMIUM":
        fee *= 0.5

    return fee


def process_transaction(transaction: Mapping[str, Any]) -> dict[str, Any]:
    """Validate and process a transaction, returning its fee details."""
    if not isinstance(transaction, Mapping):
        raise ValueError("transaction must be a mapping")

    required_fields = ("transaction_id", "amount", "customer_type")
    missing_fields = [field for field in required_fields if field not in transaction]
    if missing_fields:
        raise ValueError(
            "missing required transaction field(s): " + ", ".join(missing_fields)
        )

    transaction_id = transaction["transaction_id"]
    if not isinstance(transaction_id, str) or not transaction_id.strip():
        raise ValueError("transaction_id must be a non-empty string")

    amount = transaction["amount"]
    customer_type = transaction["customer_type"]
    if not isinstance(customer_type, str):
        raise ValueError("customer_type must be REGULAR or PREMIUM")

    fee = calculate_fee(amount, customer_type)
    final_amount = float(amount) + fee

    return {
        "transaction_id": transaction_id,
        "amount": amount,
        "fee": fee,
        "final_amount": final_amount
    }
