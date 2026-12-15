from app.models.employee import Employee
from app.repositories.employee_repository import (
    DuplicateEmailError,
    EmployeeRepository,
)


class EmployeeNotFoundError(Exception):
    pass


class EmployeeService:
    def __init__(self, repository: EmployeeRepository):
        self.repository = repository

    def create(self, data: dict) -> Employee:
        existing = self.repository.get_by_email(data["email"])
        if existing:
            raise DuplicateEmailError("Email already exists")
        return self.repository.create(data)

    def get(self, employee_id: int) -> Employee:
        employee = self.repository.get_by_id(employee_id)
        if employee is None:
            raise EmployeeNotFoundError("Employee does not exist")
        return employee

    def list(self, offset: int = 0, limit: int = 100) -> list[Employee]:
        return self.repository.get_all(offset=offset, limit=limit)

    def update(self, employee_id: int, data: dict) -> Employee:
        employee = self.get(employee_id)
        new_email = data.get("email")
        if new_email:
            existing = self.repository.get_by_email(new_email)
            if existing and existing.id != employee_id:
                raise DuplicateEmailError("Email already exists")
        return self.repository.update(employee, data)

    def delete(self, employee_id: int) -> None:
        employee = self.get(employee_id)
        self.repository.delete(employee)
