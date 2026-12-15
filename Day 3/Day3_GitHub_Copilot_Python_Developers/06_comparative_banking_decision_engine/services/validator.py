from models.transaction import Transaction

SUPPORTED_CURRENCIES = {"INR", "USD", "EUR"}
SUPPORTED_TYPES = {"DOMESTIC", "INTERNATIONAL"}


def validate_transaction(transaction: Transaction) -> None:
    if not transaction.transaction_id or not transaction.transaction_id.strip():
        raise ValueError("Transaction ID is mandatory")
    if not transaction.source_account or not transaction.source_account.strip():
        raise ValueError("Source account is mandatory")
    if not transaction.destination_account or not transaction.destination_account.strip():
        raise ValueError("Destination account is mandatory")
    if transaction.source_account == transaction.destination_account:
        raise ValueError("Source and destination accounts must differ")
    if not transaction.amount.is_finite() or transaction.amount <= 0:
        raise ValueError("Amount must be positive and finite")
    if transaction.currency not in SUPPORTED_CURRENCIES:
        raise ValueError("Unsupported currency")
    if transaction.transaction_type not in SUPPORTED_TYPES:
        raise ValueError("Unsupported transaction type")
