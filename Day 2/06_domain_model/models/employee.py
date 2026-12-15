from dataclasses import dataclass
from decimal import Decimal
import re
from models.address import Address
from models.department import Department


@dataclass
class Employee:
    employee_id: int
    name: str
    email: str
    salary: Decimal
    department: Department
    address: Address
    active: bool = True

    def __post_init__(self) -> None:
        if type(self.employee_id) is not int or self.employee_id <= 0:
            raise ValueError("employee_id must be a positive integer")
        if not self.name.strip():
            raise ValueError("name cannot be blank")
        if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", self.email):
            raise ValueError("email is invalid")
        if not isinstance(self.salary, Decimal) or not self.salary.is_finite() or self.salary <= 0:
            raise ValueError("salary must be a positive finite Decimal")
        if not isinstance(self.department, Department):
            raise ValueError("department must be a Department")
        if not isinstance(self.address, Address):
            raise ValueError("address must be an Address")
