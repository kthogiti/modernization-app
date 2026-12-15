from decimal import Decimal

DOMESTIC_RATE = Decimal("0.005")
INTERNATIONAL_RATE = Decimal("0.015")


def calculate_fee(amount: Decimal, transaction_type: str) -> Decimal:
    if not amount.is_finite() or amount <= 0:
        raise ValueError("Amount must be positive and finite")
    rates = {
        "DOMESTIC": DOMESTIC_RATE,
        "INTERNATIONAL": INTERNATIONAL_RATE,
    }
    if transaction_type not in rates:
        raise ValueError("Unsupported transaction type")
    return amount * rates[transaction_type]
