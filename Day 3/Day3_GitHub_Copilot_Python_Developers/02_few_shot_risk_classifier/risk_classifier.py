def classify_transaction(amount: int | float) -> str:
    """Classify amount using the example-derived training thresholds."""
    if isinstance(amount, bool) or not isinstance(amount, (int, float)):
        raise ValueError("Amount must be numeric")
    if amount <= 0:
        raise ValueError("Amount must be positive")
    if amount <= 10_000:
        return "LOW"
    if amount <= 100_000:
        return "MEDIUM"
    if amount <= 500_000:
        return "HIGH"
    return "CRITICAL"
