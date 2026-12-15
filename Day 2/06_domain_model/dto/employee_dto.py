from dataclasses import dataclass
from decimal import Decimal


@dataclass
class EmployeeDTO:
    employee_id: int
    name: str
    email: str
    salary: Decimal
    department_name: str
    city: str
    state: str
    active: bool
