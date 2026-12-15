from decimal import Decimal
import pytest
from src.payment_rules import validate_payment


def test_valid_domestic_payment():
    validate_payment(Decimal("25.00"), "domestic")


def test_valid_international_payment():
    validate_payment(Decimal("250.00"), "international")


def test_rejects_zero_amount():
    with pytest.raises(ValueError):
        validate_payment(Decimal("0"), "domestic")


def test_rejects_unknown_type():
    with pytest.raises(ValueError):
        validate_payment(Decimal("25"), "crypto")
