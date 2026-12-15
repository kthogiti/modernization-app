# Demo 01 – Python Refresher

## Goal
Refresh Python collections, comprehensions, functions, type hints, exceptions and classes before using Copilot.

## Run
From this folder:
```bash
python main.py
```

## Step-by-step in VS Code
1. Open `01_python_refresher` in VS Code.
2. Read `main.py` and run it once.
3. Change the sample employee records and rerun.
4. Select one function and ask Copilot to explain it.
5. Ask Copilot to generate an additional function that filters employees by department.
6. Compare its result with the existing code and test it.

## Copilot prompt
```text
Review this Python refresher module. Explain the use of type hints,
list comprehensions, exception handling and dataclasses. Then add
a function that returns employees in a requested department.
Do not change existing functions. Include a type hint and docstring.
```
# Inline example of using the function
def calculate_employee_bonus(
    salary: float,
    performance_rating: int
) -> float:
    # Calculate employee bonus based on performance rating

print(calculate_employee_bonus(75000, 5))
### 

Python examples
Example 1: List and dictionary
employees = [    {"id": 101, "name": "John", "salary": 75000},    {"id": 102, "name": "Sarah", "salary": 85000},    {"id": 103, "name": "David", "salary": 65000}]# Find employees earning more than 70000high_earners = [    emp for emp in employees    if emp["salary"] > 70000]print(high_earners)



Example 2: Functions and type hints
def calculate_bonus(    salary: float,    percentage: float) -> float:    return salary * percentage / 100bonus = calculate_bonus(75000, 10)print(bonus)



Example 3: Exception handling
def divide_numbers(a: float, b: float) -> float:    try:        return a / b    except ZeroDivisionError:        raise ValueError("Divisor cannot be zero")



Example 4: Object-oriented programming
class Employee:    def __init__(        self,        employee_id: int,        name: str,        salary: float    ):        self.employee_id = employee_id        self.name = name        self.salary = salary    def annual_salary(self) -> float:        return self.salary * 12employee = Employee(101, "John", 75000)print(employee.annual_salary())



3.3 Exercise: Python refresher
Ask participants to write the following without Copilot first:
- Filter employees earning more than ₹70,000.
- Calculate annual salary.
- Sort employees by salary.
- Handle invalid salary values.
- Create an Employee class

