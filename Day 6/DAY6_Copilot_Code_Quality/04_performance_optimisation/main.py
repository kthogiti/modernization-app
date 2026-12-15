from transaction_lookup import find_approved_transactions

transactions = [
    {"id": f"TXN{i}", "amount": i * 100}
    for i in range(1000)
]
approved_ids = [f"TXN{i}" for i in range(0, 1000, 2)]

matches = find_approved_transactions(transactions, approved_ids)
print(f"Matched transactions: {len(matches)}")
print(matches[:5])
