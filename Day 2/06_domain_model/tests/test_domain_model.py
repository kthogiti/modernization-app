from decimal import Decimal
import pytest
from models.address import Address
from models.department import Department
from models.employee import Employee
from mappers.employee_mapper import EmployeeMapper


def make_employee():
    return Employee(
        101, "Asha Rao", "asha@example.com", Decimal("85000.00"),
        Department(10, "Engineering"),
        Address("10 Park Road", "Pune", "Maharashtra", "411001", "India")
    )


def test_employee_to_dto():
    dto = EmployeeMapper.to_dto(make_employee())
    assert dto.department_name == "Engineering"
    assert dto.city == "Pune"


def test_invalid_salary_rejected():
    with pytest.raises(ValueError):
        Employee(
            101, "Asha", "asha@example.com", Decimal("0"),
            Department(10, "Engineering"),
            Address("Road", "Pune", "MH", "411001", "India")
        )
