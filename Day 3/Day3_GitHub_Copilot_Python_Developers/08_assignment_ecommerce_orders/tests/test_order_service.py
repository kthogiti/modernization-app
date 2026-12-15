from decimal import Decimal
import pytest
from order_service import Order, calculate_order


def test_premium_order_gets_discount_and_free_shipping():
    result = calculate_order(Order("O1", "PREMIUM", Decimal("6000"), True))
    assert result["discount"] == Decimal("600.00")
    assert result["shipping"] == Decimal("0.00")
    assert result["total"] == Decimal("5400.00")


def test_standard_small_order_pays_shipping():
    result = calculate_order(Order("O2", "STANDARD", Decimal("1000"), True))
    assert result["shipping"] == Decimal("100.00")
    assert result["total"] == Decimal("1100.00")


def test_unavailable_item_rejects_order():
    result = calculate_order(Order("O3", "STANDARD", Decimal("1000"), False))
    assert result["status"] == "REJECTED"


def test_invalid_subtotal_rejected():
    with pytest.raises(ValueError):
        calculate_order(Order("O4", "STANDARD", Decimal("0"), True))
