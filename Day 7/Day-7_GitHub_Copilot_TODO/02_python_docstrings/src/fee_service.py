from decimal import Decimal, ROUND_HALF_UP

# TODO: Ask Copilot to add an accurate Google-style module docstring.


class FeeCalculationError(ValueError):
    # TODO: Ask Copilot to document when this exception is raised.
    pass


def calculate_fee(amount: Decimal, transaction_type: str) -> Decimal:
    # TODO: Ask Copilot to generate Args, Returns, Raises and business-rule docs.
    if not isinstance(amount, Decimal):
        raise FeeCalculationError("amount must be a Decimal")
    if amount <= Decimal("0"):
        raise FeeCalculationError("amount must be positive")
    rates = {"domestic": Decimal("0.010"), "international": Decimal("0.025")}
    if transaction_type not in rates:
        raise FeeCalculationError("transaction_type must be domestic or international")
    calculated = (amount * rates[transaction_type]).quantize(
        Decimal("0.01"), rounding=ROUND_HALF_UP
    )
    return max(calculated, Decimal("1.00"))
