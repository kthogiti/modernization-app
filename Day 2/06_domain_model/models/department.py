from dataclasses import dataclass


@dataclass
class Department:
    department_id: int
    department_name: str
    description: str | None = None

    def __post_init__(self) -> None:
        if type(self.department_id) is not int or self.department_id <= 0:
            raise ValueError("department_id must be a positive integer")
        if not self.department_name.strip():
            raise ValueError("department_name cannot be blank")
