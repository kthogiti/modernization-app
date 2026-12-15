from decimal import Decimal


def determine_decision(
    amount: Decimal,
    transaction_type: str,
    risk_category: str,
) -> str:
    if risk_category == "CRITICAL":
        return "ENHANCED_REVIEW"
    if risk_category == "HIGH":
        return "PENDING_APPROVAL"
    if transaction_type == "INTERNATIONAL" and amount > Decimal("100000"):
        return "PENDING_APPROVAL"
    return "APPROVED"
