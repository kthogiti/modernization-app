from transaction_validator import validate_transaction

sample = {
    "transaction_id": "TXN1001",
    "amount": 650_000,
    "currency": "INR",
}

if __name__ == "__main__":
    print(validate_transaction(sample))
