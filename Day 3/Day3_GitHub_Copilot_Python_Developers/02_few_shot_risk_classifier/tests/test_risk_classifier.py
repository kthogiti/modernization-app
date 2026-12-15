import pytest
from risk_classifier import classify_transaction


@pytest.mark.parametrize(
    ("amount", "expected"),
    [
        (5_000, "LOW"),
        (75_000, "MEDIUM"),
        (250_000, "HIGH"),
        (750_000, "CRITICAL"),
        (10_000, "LOW"),
        (10_001, "MEDIUM"),
        (100_000, "MEDIUM"),
        (100_001, "HIGH"),
        (500_000, "HIGH"),
        (500_001, "CRITICAL"),
    ],
)
def test_risk_categories(amount, expected):
    assert classify_transaction(amount) == expected


@pytest.mark.parametrize("amount", [0, -1, "500", None, True])
def test_invalid_amount_raises_value_error(amount):
    with pytest.raises(ValueError):
        classify_transaction(amount)
