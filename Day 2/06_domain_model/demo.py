from decimal import Decimal
from models.address import Address
from models.department import Department
from models.employee import Employee
from mappers.employee_mapper import EmployeeMapper


def main():
    employee = Employee(
        employee_id=101,
        name="Asha Rao",
        email="asha@example.com",
        salary=Decimal("85000.00"),
        department=Department(10, "Engineering"),
        address=Address("10 Park Road", "Pune", "Maharashtra", "411001", "India"),
    )
    dto = EmployeeMapper.to_dto(employee)
    print(dto)


if __name__ == "__main__":
    main()
