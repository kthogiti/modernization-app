from datetime import datetime, timezone
from typing import Any


class AuditRepository:
    """Educational in-memory audit store; not production persistence."""

    def __init__(self) -> None:
        self._records: list[dict[str, Any]] = []

    def record(
        self,
        transaction_id: str,
        risk: str,
        decision: str,
        reason: str,
    ) -> None:
        self._records.append({
            "transaction_id": transaction_id,
            "risk": risk,
            "decision": decision,
            "reason": reason,
            "timestamp": datetime.now(timezone.utc).isoformat(),
        })

    def get_all(self) -> list[dict[str, Any]]:
        return [record.copy() for record in self._records]
