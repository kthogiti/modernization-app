import pytest
from models.employee import Employee
from services.employee_service import EmployeeService, EmployeeNotFoundException


class FakeRepository:
    def __init__(self, employee=None):
        self.employee = employee

    def find_by_id(self, employee_id: int):
        return self.employee


def test_returns_employee_when_found():
    employee = Employee(101, "Asha", 80000)
    service = EmployeeService(FakeRepository(employee))
    assert service.get_employee_by_id(101) == employee


def test_raises_when_employee_missing():
    service = EmployeeService(FakeRepository())
    with pytest.raises(EmployeeNotFoundException):
        service.get_employee_by_id(999)
