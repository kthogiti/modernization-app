from decimal import Decimal
from models.transaction import Transaction
from repositories.audit_repository import AuditRepository
from services.transaction_service import TransactionService


def build_sample_transactions() -> list[Transaction]:
    return [
        Transaction("TXN001", "ACC100", "ACC200", Decimal("5000"), "INR", "DOMESTIC"),
        Transaction("TXN002", "ACC100", "ACC300", Decimal("250000"), "INR", "DOMESTIC"),
        Transaction("TXN003", "ACC100", "ACC400", Decimal("600000"), "USD", "INTERNATIONAL"),
        Transaction("TXN004", "ACC100", "ACC500", Decimal("150000"), "EUR", "INTERNATIONAL"),
    ]


if __name__ == "__main__":
    audit = AuditRepository()
    service = TransactionService(audit)
    for txn in build_sample_transactions():
        print(service.process(txn))
    print("\nAUDIT RECORDS")
    for record in audit.get_all():
        print(record)
