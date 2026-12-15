from dataclasses import dataclass, field
from datetime import date, timedelta


@dataclass
class LeaveManager:
    annual_entitlement: int = 20
    approval_threshold: int = 5
    _approved_days: dict[str, int] = field(default_factory=dict)
    _history: list[dict[str, str | int]] = field(default_factory=list)

    def apply_leave(
        self,
        employee_id: str,
        start_date: date,
        end_date: date,
        today: date | None = None,
    ) -> dict[str, str | int]:
        today = today or date.today()
        if not employee_id.strip():
            raise ValueError("Employee ID is required")
        if start_date < today:
            raise ValueError("Past leave dates are not allowed")
        if end_date < start_date:
            raise ValueError("End date cannot be before start date")

        # Training simplification: count calendar days, not working days.
        days = (end_date - start_date).days + 1
        used = self._approved_days.get(employee_id, 0)
        if used + days > self.annual_entitlement:
            raise ValueError("Insufficient leave balance")

        status = "PENDING_MANAGER_APPROVAL" if days > self.approval_threshold else "APPROVED"
        if status == "APPROVED":
            self._approved_days[employee_id] = used + days

        record = {
            "employee_id": employee_id,
            "start_date": start_date.isoformat(),
            "end_date": end_date.isoformat(),
            "days": days,
            "status": status,
        }
        self._history.append(record)
        return record

    def balance(self, employee_id: str) -> int:
        return self.annual_entitlement - self._approved_days.get(employee_id, 0)

    def history(self) -> list[dict[str, str | int]]:
        return [record.copy() for record in self._history]
