from models import Transaction
from validator import validate_transaction
from risk_engine import classify_risk
from approval_engine import determine_decision


def evaluate_transaction(transaction: Transaction) -> dict[str, str]:
    validate_transaction(transaction)
    risk = classify_risk(transaction.amount)
    decision = determine_decision(risk)
    return {
        "transaction_id": transaction.transaction_id,
        "risk": risk,
        "decision": decision,
    }
