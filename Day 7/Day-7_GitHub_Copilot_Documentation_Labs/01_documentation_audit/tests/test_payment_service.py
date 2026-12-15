from decimal import Decimal
import pytest
from src.payment_service import (
    PaymentValidationError,
    calculate_processing_fee,
    create_payment,
)


def test_domestic_fee_has_minimum():
    assert calculate_processing_fee(Decimal("10"), "domestic") == Decimal("1.00")


def test_international_fee():
    assert calculate_processing_fee(Decimal("1000"), "international") == Decimal("25.00")


def test_invalid_payment_type():
    with pytest.raises(PaymentValidationError):
        calculate_processing_fee(Decimal("100"), "crypto")


def test_create_payment():
    result = create_payment(" P-100 ", "100.00", "domestic")
    assert result["reference"] == "P-100"
    assert result["status"] == "ACCEPTED"
