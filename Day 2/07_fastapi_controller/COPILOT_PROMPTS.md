# Copilot Prompts – FastAPI Controller

## Pydantic request and response models
```text
Create Pydantic v2 schemas for employee create, update and response.
Validate name length, email format and positive Decimal salary.
Support partial update with optional fields. Enable from_attributes
for response objects. Use Field constraints and type hints.
```

## REST controller
```text
Create a FastAPI router for Employee CRUD.
Use response models and correct status codes: POST 201, GET 200,
PUT 200, DELETE 204, not found 404, duplicate email 409.
Use dependency injection for the service. Keep business logic out
of the route functions.
```

## Error envelope
```text
Implement a consistent error envelope:
{"success": false, "error": {"code": "...", "message": "..."}}
Add handlers for domain exceptions and RequestValidationError.
Do not expose stack traces or internal exception details.
```
