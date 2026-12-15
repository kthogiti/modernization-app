from decimal import Decimal
import pytest
from models import Transaction
from transaction_service import evaluate_transaction


def make_txn(amount=Decimal("5000"), currency="INR"):
    return Transaction("T1", "A1", "A2", amount, currency)


def test_low_transaction_is_approved():
    assert evaluate_transaction(make_txn())["decision"] == "APPROVED"


def test_high_transaction_requires_approval():
    result = evaluate_transaction(make_txn(Decimal("250000")))
    assert result["risk"] == "HIGH"
    assert result["decision"] == "PENDING_APPROVAL"


def test_invalid_currency_is_rejected():
    with pytest.raises(ValueError):
        evaluate_transaction(make_txn(currency="GBP"))
