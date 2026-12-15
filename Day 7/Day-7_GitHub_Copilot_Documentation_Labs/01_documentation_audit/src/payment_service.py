from decimal import Decimal, InvalidOperation


class PaymentValidationError(ValueError):
    """Raised when a payment request contains invalid data."""


def calculate_processing_fee(amount: Decimal, payment_type: str) -> Decimal:
    if not isinstance(amount, Decimal):
        raise PaymentValidationError("amount must be Decimal")
    if amount <= Decimal("0"):
        raise PaymentValidationError("amount must be greater than zero")

    rates = {"domestic": Decimal("0.010"), "international": Decimal("0.025")}
    if payment_type not in rates:
        raise PaymentValidationError("unsupported payment type")

    fee = (amount * rates[payment_type]).quantize(Decimal("0.01"))
    return max(fee, Decimal("1.00"))


def create_payment(reference: str, amount: str, payment_type: str) -> dict:
    if not reference or not reference.strip():
        raise PaymentValidationError("reference is required")
    try:
        value = Decimal(amount)
    except (InvalidOperation, TypeError):
        raise PaymentValidationError("amount must be a valid decimal") from None

    fee = calculate_processing_fee(value, payment_type)
    return {
        "reference": reference.strip(),
        "amount": str(value.quantize(Decimal("0.01"))),
        "payment_type": payment_type,
        "fee": str(fee),
        "status": "ACCEPTED",
    }
