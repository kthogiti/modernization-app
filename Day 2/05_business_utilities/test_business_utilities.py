from datetime import date, datetime
from decimal import Decimal
import pytest
from business_utilities import (
    round_currency, validate_date_range, normalize_string, calculate_pagination
)


def test_currency_rounding_half_up():
    assert round_currency(125.455) == Decimal("125.46")
    assert round_currency(125.456) == Decimal("125.46")


def test_currency_rejects_boolean_and_infinity():
    with pytest.raises(ValueError):
        round_currency(True)
    with pytest.raises(ValueError):
        round_currency(float("inf"))


def test_date_range_valid_and_invalid():
    assert validate_date_range(date(2026, 1, 1), date(2026, 1, 31))
    with pytest.raises(ValueError):
        validate_date_range(date(2026, 1, 31), date(2026, 1, 1))


def test_date_range_rejects_datetime():
    with pytest.raises(ValueError):
        validate_date_range(datetime.now(), date.today())


def test_normalization():
    assert normalize_string("  JOHN   DOE\t") == "john doe"


def test_pagination():
    assert calculate_pagination(100, 2, 10)["offset"] == 10
    assert calculate_pagination(0, 1, 10)["total_pages"] == 0


def test_pagination_rejects_bool():
    with pytest.raises(ValueError):
        calculate_pagination(True, 1, 10)
