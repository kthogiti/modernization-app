from decimal import Decimal
import pytest
from src.fee_service import FeeCalculationError, calculate_fee


def test_domestic_minimum_fee():
    assert calculate_fee(Decimal("10"), "domestic") == Decimal("1.00")


def test_international_fee():
    assert calculate_fee(Decimal("1000"), "international") == Decimal("25.00")


def test_rejects_zero():
    with pytest.raises(FeeCalculationError):
        calculate_fee(Decimal("0"), "domestic")


def test_rejects_unknown_type():
    with pytest.raises(FeeCalculationError):
        calculate_fee(Decimal("100"), "other")
