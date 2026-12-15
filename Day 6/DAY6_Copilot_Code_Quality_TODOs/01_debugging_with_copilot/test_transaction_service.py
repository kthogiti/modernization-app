import math

import pytest

from transaction_service import calculate_fee, process_transaction


@pytest.mark.parametrize(
    ("amount", "customer_type", "expected_fee"),
    [
        (25000, "REGULAR", 1250),
        (50000, "REGULAR", 2500),
        (50001, "REGULAR", 1000.02),
        (100000, "REGULAR", 2000),
        (100001, "REGULAR", 1000.01),
        (25000, "PREMIUM", 625),
        (75000, "PREMIUM", 750),
        (150000, "PREMIUM", 750),
    ],
)
def test_calculate_fee_regular_and_premium_slabs(
    amount, customer_type, expected_fee
):
    assert calculate_fee(amount, customer_type) == pytest.approx(expected_fee)


@pytest.mark.parametrize("amount", [0, -1, -5000])
def test_calculate_fee_rejects_zero_and_negative_amounts(amount):
    with pytest.raises(ValueError, match="greater than zero"):
        calculate_fee(amount, "REGULAR")


@pytest.mark.parametrize("customer_type", ["VIP", "premium", "", None])
def test_calculate_fee_rejects_invalid_customer_types(customer_type):
    with pytest.raises(ValueError, match="REGULAR or PREMIUM"):
        calculate_fee(100, customer_type)


@pytest.mark.parametrize(
    "amount",
    ["100", None, True, math.nan, math.inf, -math.inf],
)
def test_calculate_fee_rejects_non_numeric_or_non_finite_amounts(amount):
    with pytest.raises(ValueError):
        calculate_fee(amount, "REGULAR")


@pytest.mark.parametrize(
    "transaction",
    [
        {},
        {"amount": 100, "customer_type": "REGULAR"},
        {"transaction_id": "TXN001", "customer_type": "REGULAR"},
        {"transaction_id": "TXN001", "amount": 100},
    ],
)
def test_process_transaction_rejects_missing_required_fields(transaction):
    with pytest.raises(ValueError, match="missing required transaction"):
        process_transaction(transaction)


@pytest.mark.parametrize("transaction_id", ["", "   ", None])
def test_process_transaction_rejects_invalid_transaction_ids(transaction_id):
    transaction = {
        "transaction_id": transaction_id,
        "amount": 100,
        "customer_type": "REGULAR",
    }
    with pytest.raises(ValueError, match="transaction_id"):
        process_transaction(transaction)


def test_process_transaction_returns_result_dictionary_keys():
    result = process_transaction(
        {
            "transaction_id": "TXN001",
            "amount": 75000,
            "customer_type": "PREMIUM",
        }
    )

    assert result == {
        "transaction_id": "TXN001",
        "amount": 75000,
        "fee": pytest.approx(750),
        "final_amount": pytest.approx(75750),
    }
