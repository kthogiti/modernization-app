from decimal import Decimal
import pytest
from models.transaction import Transaction
from services.validator import validate_transaction


def valid_transaction(**overrides):
    data = dict(
        transaction_id="T1",
        source_account="A1",
        destination_account="A2",
        amount=Decimal("100"),
        currency="INR",
        transaction_type="DOMESTIC",
    )
    data.update(overrides)
    return Transaction(**data)


def test_valid_transaction_passes():
    validate_transaction(valid_transaction())


@pytest.mark.parametrize(
    "overrides",
    [
        {"transaction_id": ""},
        {"source_account": ""},
        {"destination_account": ""},
        {"destination_account": "A1"},
        {"amount": Decimal("0")},
        {"amount": Decimal("-1")},
        {"amount": Decimal("NaN")},
        {"currency": "GBP"},
        {"transaction_type": "OTHER"},
    ],
)
def test_invalid_transaction_fails(overrides):
    with pytest.raises(ValueError):
        validate_transaction(valid_transaction(**overrides))
