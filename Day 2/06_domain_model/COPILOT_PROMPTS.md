# Copilot Prompts – Domain Model

Use one prompt per file. Attach the related files when asking Copilot to generate
imports, relationships or mapping logic.

## Address
```text
Create an Address dataclass with street, city, state, postal_code and country.
Use type hints and reject blank mandatory fields in __post_init__.
```

## Department
```text
Create a Department dataclass with department_id, department_name and
optional description. Validate positive ID and non-empty department name.
```

## Employee
```text
Create an Employee dataclass with employee_id, name, email, Decimal salary,
Department, Address and active=True. Validate positive ID and salary,
non-empty name and valid email. Use type hints.
```

## DTO
```text
Create EmployeeDTO with employee_id, name, email, salary, department_name,
city, state and active. Keep it independent of the domain object graph.
```

## Repository interface
```text
Create an EmployeeRepository abstract base class with save, find_by_id,
find_all, update and delete methods. Use type hints and suitable return types.
```

## Mapper
```text
Create EmployeeMapper with to_dto(employee) and to_entity(dto).
Map department and address fields correctly. Keep conversion logic clear
and validate missing or invalid values.
```
