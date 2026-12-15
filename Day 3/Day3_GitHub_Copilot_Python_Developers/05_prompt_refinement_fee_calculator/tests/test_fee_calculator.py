from decimal import Decimal
import pytest
from fee_calculator import calculate_transaction_fee


def test_domestic_fee():
    assert calculate_transaction_fee(Decimal("10000"), "DOMESTIC") == Decimal("50.00")


def test_international_fee_is_capped():
    assert calculate_transaction_fee(Decimal("100000"), "INTERNATIONAL") == Decimal("500.00")


def test_minimum_fee_applies():
    assert calculate_transaction_fee(Decimal("100"), "DOMESTIC") == Decimal("10.00")


@pytest.mark.parametrize("amount", [0, -1, True, "not-money", Decimal("NaN")])
def test_invalid_amount_rejected(amount):
    with pytest.raises(ValueError):
        calculate_transaction_fee(amount, "DOMESTIC")


def test_unknown_type_rejected():
    with pytest.raises(ValueError):
        calculate_transaction_fee(Decimal("100"), "OTHER")
