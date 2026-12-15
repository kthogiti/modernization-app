from decimal import Decimal
from models import Transaction
from transaction_service import evaluate_transaction

if __name__ == "__main__":
    transaction = Transaction(
        "TXN-3001", "ACC-100", "ACC-200", Decimal("250000"), "INR"
    )
    print(evaluate_transaction(transaction))
