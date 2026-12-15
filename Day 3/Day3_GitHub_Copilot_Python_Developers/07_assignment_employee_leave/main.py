from datetime import date, timedelta
from leave_manager import LeaveManager

if __name__ == "__main__":
    manager = LeaveManager()
    result = manager.apply_leave(
        "EMP001", date.today() + timedelta(days=2),
        date.today() + timedelta(days=4)
    )
    print(result)
    print("Remaining balance:", manager.balance("EMP001"))
