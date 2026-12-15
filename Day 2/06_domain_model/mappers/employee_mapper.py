from dto.employee_dto import EmployeeDTO
from models.address import Address
from models.department import Department
from models.employee import Employee


class EmployeeMapper:
    @staticmethod
    def to_dto(employee: Employee) -> EmployeeDTO:
        return EmployeeDTO(
            employee_id=employee.employee_id,
            name=employee.name,
            email=employee.email,
            salary=employee.salary,
            department_name=employee.department.department_name,
            city=employee.address.city,
            state=employee.address.state,
            active=employee.active,
        )

    @staticmethod
    def to_entity(dto: EmployeeDTO) -> Employee:
        return Employee(
            employee_id=dto.employee_id,
            name=dto.name,
            email=dto.email,
            salary=dto.salary,
            department=Department(1, dto.department_name),
            address=Address(
                street="Not supplied",
                city=dto.city,
                state=dto.state,
                postal_code="Not supplied",
                country="Not supplied",
            ),
            active=dto.active,
        )
