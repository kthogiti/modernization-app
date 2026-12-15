from decimal import Decimal
import pytest
from fee_service import calculate_fee


def test_domestic_fee():
    assert calculate_fee(Decimal("10000"), "DOMESTIC") == Decimal("50.000")


def test_international_fee():
    assert calculate_fee(Decimal("10000"), "INTERNATIONAL") == Decimal("150.000")


def test_invalid_amount():
    with pytest.raises(ValueError):
        calculate_fee(Decimal("0"), "DOMESTIC")
