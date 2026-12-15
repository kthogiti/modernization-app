import pytest
from transaction_validator import validate_transaction


def test_valid_small_transaction_is_approved():
    result = validate_transaction({"amount": 10_000, "currency": "INR"})
    assert result["status"] == "APPROVED"
    assert result["approval_required"] is False


def test_amount_above_threshold_requires_approval():
    result = validate_transaction({"amount": 500_001, "currency": "INR"})
    assert result["status"] == "PENDING_APPROVAL"
    assert result["approval_required"] is True


@pytest.mark.parametrize("amount", [0, -1, 1_000_001, True, "100"])
def test_invalid_amount_is_rejected(amount):
    result = validate_transaction({"amount": amount, "currency": "INR"})
    assert result["status"] == "REJECTED"


def test_unsupported_currency_is_rejected():
    result = validate_transaction({"amount": 100, "currency": "GBP"})
    assert result["status"] == "REJECTED"
