from abc import ABC, abstractmethod
from models.employee import Employee


class EmployeeRepository(ABC):
    @abstractmethod
    def find_by_id(self, employee_id: int) -> Employee | None:
        raise NotImplementedError
