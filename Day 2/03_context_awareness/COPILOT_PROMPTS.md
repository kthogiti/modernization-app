# Copilot Prompts – Context Awareness

## Prompt A – Limited context
```text
Generate a method named get_employee_by_id that accepts employee_id
and returns an employee.
```

## Prompt B – Explicit context
Attach `models/employee.py`, `repositories/employee_repository.py`
and `tests/test_employee_service.py`, then use:

```text
Implement get_employee_by_id in EmployeeService.

Requirements:
1. Accept employee_id as an integer.
2. Use EmployeeRepository.find_by_id().
3. Return the Employee model when found.
4. Raise EmployeeNotFoundException when not found.
5. Follow the model and repository interface.
6. Use Python type hints.
7. Satisfy the supplied tests.
8. Do not modify the repository interface.
```

## Comparison checklist
- Does it use the repository contract?
- Does it handle a missing employee?
- Are type hints present?
- Does it follow the project's exception convention?
- Do the tests pass?
- Did it introduce unnecessary dependencies or side effects?
