"""Starter: JSON parsing, serialization and employee data contract."""

import json
from typing import TypedDict

from pydantic import BaseModel, Field, ValidationError


class EmployeeShape(TypedDict):
    """TODO 1: Declare the expected employee dictionary fields and types."""
    # TODO: Add employee_id, name, department, salary and active.
    ...


class Employee(BaseModel):
    """TODO 2: Define a runtime-validated employee contract."""
    # TODO: Add required fields and constraints:
    # employee_id > 0, name length >= 2, salary > 0, active defaults True.
    ...


EMPLOYEE_JSON = """
{
    "employee_id": 101,
    "name": "Rahul",
    "department": "Technology",
    "salary": 85000,
    "active": true
}
"""


def main() -> None:
    # TODO 3: Parse EMPLOYEE_JSON using json.loads().
    raw_data = None

    # TODO 4: Validate raw_data using Employee.model_validate().
    employee = None

    # TODO 5: Convert the model to a dict and serialize it with json.dumps(indent=4).
    serialized = None
    print("Serialized JSON:", serialized)

    # TODO 6: Write the dictionary to employee_output.json with json.dump(),
    # then read it back with json.load() using UTF-8 and context managers.

    # TODO 7: Demonstrate a validation failure for a negative salary.
    # Catch pydantic.ValidationError and display a useful message.


if __name__ == "__main__":
    main()
