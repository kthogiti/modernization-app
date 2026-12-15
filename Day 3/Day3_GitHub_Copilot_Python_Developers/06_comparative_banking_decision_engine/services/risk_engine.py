from decimal import Decimal


def classify_risk(amount: Decimal) -> str:
    if not amount.is_finite() or amount <= 0:
        raise ValueError("Amount must be positive and finite")
    if amount <= Decimal("10000"):
        return "LOW"
    if amount <= Decimal("100000"):
        return "MEDIUM"
    if amount <= Decimal("500000"):
        return "HIGH"
    return "CRITICAL"
