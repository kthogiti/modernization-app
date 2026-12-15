from typing import Any

SUPPORTED_CURRENCIES = {"INR", "USD", "EUR"}
MAX_AMOUNT = 1_000_000.00
APPROVAL_THRESHOLD = 500_000.00


def validate_transaction(transaction: dict[str, Any]) -> dict[str, Any]:
    """Validate a transaction using the fictional training rules."""
    amount = transaction.get("amount")
    currency = transaction.get("currency")

    if isinstance(amount, bool) or not isinstance(amount, (int, float)):
        return {
            "status": "REJECTED",
            "message": "Invalid transaction amount",
            "approval_required": False,
        }

    if amount <= 0:
        return {
            "status": "REJECTED",
            "message": "Amount must be greater than zero",
            "approval_required": False,
        }

    if amount > MAX_AMOUNT:
        return {
            "status": "REJECTED",
            "message": "Maximum transaction limit exceeded",
            "approval_required": False,
        }

    if currency not in SUPPORTED_CURRENCIES:
        return {
            "status": "REJECTED",
            "message": "Unsupported currency",
            "approval_required": False,
        }

    approval_required = amount > APPROVAL_THRESHOLD
    return {
        "status": "PENDING_APPROVAL" if approval_required else "APPROVED",
        "message": "Transaction validated",
        "approval_required": approval_required,
    }
