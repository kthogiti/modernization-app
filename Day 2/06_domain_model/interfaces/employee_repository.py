from abc import ABC, abstractmethod
from models.employee import Employee


class EmployeeRepository(ABC):
    @abstractmethod
    def save(self, employee: Employee) -> Employee:
        raise NotImplementedError

    @abstractmethod
    def find_by_id(self, employee_id: int) -> Employee | None:
        raise NotImplementedError

    @abstractmethod
    def find_all(self) -> list[Employee]:
        raise NotImplementedError

    @abstractmethod
    def update(self, employee_id: int, employee: Employee) -> Employee:
        raise NotImplementedError

    @abstractmethod
    def delete(self, employee_id: int) -> bool:
        raise NotImplementedError
