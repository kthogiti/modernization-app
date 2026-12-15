from dataclasses import dataclass


@dataclass
class Employee:
    employee_id: int
    name: str
    salary: float
    department: str
    active: bool = True

    def annual_salary(self) -> float:
        return self.salary * 12


def calculate_bonus(salary: float, percentage: float) -> float:
    if salary < 0 or percentage < 0:
        raise ValueError("Salary and percentage must be non-negative")
    return salary * percentage / 100


def high_earners(employees: list[Employee], threshold: float) -> list[Employee]:
    return [employee for employee in employees if employee.salary > threshold]


def safe_divide(dividend: float, divisor: float) -> float:
    if divisor == 0:
        raise ValueError("Divisor cannot be zero")
    return dividend / divisor


def main() -> None:
    employees = [
        Employee(101, "John", 75000, "Engineering"),
        Employee(102, "Sarah", 85000, "Operations"),
        Employee(103, "David", 65000, "Engineering"),
    ]

    print("High earners:", high_earners(employees, 70000))
    print("John annual salary:", employees[0].annual_salary())
    print("John bonus:", calculate_bonus(employees[0].salary, 10))
    print("Division:", safe_divide(10, 2))



if __name__ == "__main__":
    main()
