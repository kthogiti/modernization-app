from transaction_lookup import find_approved_transactions


def test_lookup_preserves_transaction_order():
    transactions = [{"id": "A"}, {"id": "B"}, {"id": "C"}]
    assert find_approved_transactions(transactions, ["C", "A"]) == [
        {"id": "A"}, {"id": "C"}
    ]
