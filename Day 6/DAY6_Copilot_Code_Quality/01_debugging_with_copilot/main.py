from transaction_service import process_transaction

transactions = [
    {"transaction_id": "TXN001", "amount": 75000, "customer_type": "PREMIUM"},
    {"transaction_id": "TXN002", "amount": -5000, "customer_type": "REGULAR"},
    {"transaction_id": "TXN003", "amount": 25000, "customer_type": "REGULAR"},
]

for transaction in transactions:
    print(process_transaction(transaction))
