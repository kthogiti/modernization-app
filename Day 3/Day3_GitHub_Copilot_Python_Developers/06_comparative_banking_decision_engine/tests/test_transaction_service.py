from decimal import Decimal
from models.transaction import Transaction
from repositories.audit_repository import AuditRepository
from services.transaction_service import TransactionService


def make_txn(amount, txn_type="DOMESTIC", currency="INR"):
    return Transaction("T1", "A1", "A2", Decimal(amount), currency, txn_type)


def test_low_domestic_transaction_is_processed():
    service = TransactionService(AuditRepository())
    result = service.process(make_txn("5000"))
    assert result["decision"] == "APPROVED"
    assert result["processing_status"] == "PROCESSED"


def test_high_transaction_is_not_processed():
    service = TransactionService(AuditRepository())
    result = service.process(make_txn("250000"))
    assert result["decision"] == "PENDING_APPROVAL"
    assert result["processing_status"] == "NOT_PROCESSED"


def test_international_150k_requires_approval():
    service = TransactionService(AuditRepository())
    result = service.process(make_txn("150000", "INTERNATIONAL", "EUR"))
    assert result["decision"] == "PENDING_APPROVAL"


def test_invalid_transaction_is_rejected_and_audited():
    audit = AuditRepository()
    service = TransactionService(audit)
    result = service.process(make_txn("-10"))
    assert result["decision"] == "REJECTED"
    assert result["processing_status"] == "NOT_PROCESSED"
    assert len(audit.get_all()) == 1
