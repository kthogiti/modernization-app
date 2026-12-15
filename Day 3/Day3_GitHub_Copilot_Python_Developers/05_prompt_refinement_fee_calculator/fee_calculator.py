from decimal import Decimal, InvalidOperation, ROUND_HALF_UP

FEE_RATES = {
    "DOMESTIC": Decimal("0.005"),
    "INTERNATIONAL": Decimal("0.015"),
}
MINIMUM_FEE = Decimal("10.00")
MAXIMUM_FEE = Decimal("500.00")
CENT = Decimal("0.01")


def calculate_transaction_fee(amount: Decimal, transaction_type: str) -> Decimal:
    """Calculate a capped transaction fee using exact decimal arithmetic."""
    if isinstance(amount, bool):
        raise ValueError("Amount must be numeric")

    try:
        value = amount if isinstance(amount, Decimal) else Decimal(str(amount))
    except (InvalidOperation, ValueError, TypeError) as exc:
        raise ValueError("Invalid amount") from exc

    if not value.is_finite() or value <= 0:
        raise ValueError("Amount must be positive and finite")

    if transaction_type not in FEE_RATES:
        raise ValueError("Unsupported transaction type")

    fee = value * FEE_RATES[transaction_type]
    fee = max(fee, MINIMUM_FEE)
    fee = min(fee, MAXIMUM_FEE)
    return fee.quantize(CENT, rounding=ROUND_HALF_UP)
