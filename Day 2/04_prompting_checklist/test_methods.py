from decimal import Decimal
import pytest
from methods import (
    celsius_to_fahrenheit,
    normalize_customer_name,
    calculate_employee_bonus,
    calculate_pagination,
    is_eligible_for_promotion,
)


def test_temperature_conversion():
    assert celsius_to_fahrenheit(0) == 32


def test_temperature_rejects_infinity():
    with pytest.raises(ValueError):
        celsius_to_fahrenheit(float("inf"))


def test_name_normalization():
    assert normalize_customer_name("  JOHN   DOE ") == "John Doe"


def test_bonus_rounding():
    assert calculate_employee_bonus(Decimal("1000"), Decimal("10")) == Decimal("100.00")


def test_pagination():
    assert calculate_pagination(100, 2, 10)["offset"] == 10


def test_zero_record_pagination():
    assert calculate_pagination(0, 1, 10)["total_pages"] == 0


def test_promotion_eligibility():
    assert is_eligible_for_promotion(4, 2, True) is True
    assert is_eligible_for_promotion(3, 5, True) is False
