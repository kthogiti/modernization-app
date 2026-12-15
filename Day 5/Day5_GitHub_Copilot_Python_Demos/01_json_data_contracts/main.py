"""JSON parsing, serialization and runtime data contract demo."""

import json
from typing import TypedDict

from pydantic import BaseModel, Field, ValidationError


class EmployeeShape(TypedDict):
    """Static description of an employee dictionary."""

    employee_id: int
    name: str
    department: str
    salary: float
    active: bool


class Employee(BaseModel):
    """Runtime-validated employee contract."""

    employee_id: int = Field(gt=0)
    name: str = Field(min_length=2)
    department: str = Field(min_length=2)
    salary: float = Field(gt=0)
    active: bool = True


def main() -> None:
    employee_json = """
    {
        "employee_id": 101,
        "name": "Rahul",
        "department": "Technology",
        "salary": 85000,
        "active": true
    }
    """

    # Parse a JSON string into a Python dictionary.
    raw_data = json.loads(employee_json)
    print("Parsed dictionary:", raw_data)

    # Validate untrusted input at runtime.
    employee = Employee.model_validate(raw_data)
    print("Validated model:", employee)

    # Convert the model to a Python dictionary and then to JSON text.
    employee_dict = employee.model_dump()
    json_text = json.dumps(employee_dict, indent=4)
    print("\nSerialized JSON:\n", json_text)

    # Demonstrate JSON file read/write APIs.
    with open("employee_output.json", "w", encoding="utf-8") as file:
        json.dump(employee_dict, file, indent=4)

    with open("employee_output.json", "r", encoding="utf-8") as file:
        loaded_data = json.load(file)

    print("\nRead back from file:", loaded_data)

    # Demonstrate validation failure without stopping the whole demo.
    invalid_data = {**raw_data, "salary": -10}
    try:
        Employee.model_validate(invalid_data)
    except ValidationError as error:
        print("\nExpected validation failure:")
        print(error)


if __name__ == "__main__":
    main()
