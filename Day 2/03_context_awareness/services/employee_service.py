from models.employee import Employee
from repositories.employee_repository import EmployeeRepository


class EmployeeNotFoundException(Exception):
    pass


class EmployeeService:
    def __init__(self, repository: EmployeeRepository):
        self.repository = repository

    def get_employee_by_id(self, employee_id: int) -> Employee:
        employee = self.repository.find_by_id(employee_id)
        if employee is None:
            raise EmployeeNotFoundException(
                f"Employee with ID {employee_id} was not found"
            )
        return employee
