from models import Transaction

SUPPORTED_CURRENCIES = {"INR", "USD", "EUR"}


def validate_transaction(transaction: Transaction) -> None:
    if not transaction.transaction_id.strip():
        raise ValueError("Transaction ID is required")
    if not transaction.source_account.strip():
        raise ValueError("Source account is required")
    if not transaction.destination_account.strip():
        raise ValueError("Destination account is required")
    if transaction.source_account == transaction.destination_account:
        raise ValueError("Source and destination must differ")
    if not transaction.amount.is_finite() or transaction.amount <= 0:
        raise ValueError("Amount must be positive and finite")
    if transaction.currency not in SUPPORTED_CURRENCIES:
        raise ValueError("Unsupported currency")
