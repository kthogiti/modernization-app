from typing import Any
from models.transaction import Transaction
from services.validator import validate_transaction
from services.risk_engine import classify_risk
from services.approval_engine import determine_decision
from repositories.audit_repository import AuditRepository


class TransactionService:
    def __init__(self, audit_repository: AuditRepository) -> None:
        self.audit_repository = audit_repository

    def evaluate(self, transaction: Transaction) -> dict[str, Any]:
        try:
            validate_transaction(transaction)
            risk = classify_risk(transaction.amount)
            decision = determine_decision(
                transaction.amount, transaction.transaction_type, risk
            )
            reason = f"Transaction classified as {risk}"
            self.audit_repository.record(
                transaction.transaction_id, risk, decision, reason
            )
            return {
                "transaction_id": transaction.transaction_id,
                "risk": risk,
                "decision": decision,
                "reason": reason,
            }
        except (ValueError, AttributeError) as exc:
            transaction_id = getattr(transaction, "transaction_id", "UNKNOWN")
            reason = str(exc)
            self.audit_repository.record(
                transaction_id, "NOT_ASSESSED", "REJECTED", reason
            )
            return {
                "transaction_id": transaction_id,
                "risk": "NOT_ASSESSED",
                "decision": "REJECTED",
                "reason": reason,
            }

    def process(self, transaction: Transaction) -> dict[str, Any]:
        result = self.evaluate(transaction)
        result["processing_status"] = (
            "PROCESSED" if result["decision"] == "APPROVED" else "NOT_PROCESSED"
        )
        return result
