# Copilot Prompts – Complete CRUD Project

Use one prompt at a time and attach the related files explicitly.

## 1. Database
```text
Create SQLAlchemy 2.x database setup for SQLite. Provide engine,
sessionmaker, declarative Base and a yield-based get_db dependency
that always closes the session. Include SQLite thread configuration.
```

## 2. ORM model
```text
Create an Employee SQLAlchemy 2.x mapped model with id, name, unique
indexed email, Numeric salary, department and active flag. Add nullability
and appropriate constraints.
```

## 3. Pydantic schemas
```text
Create Pydantic v2 EmployeeCreate, EmployeeUpdate and EmployeeResponse.
Validate email, positive Decimal salary and field lengths. Support partial
updates by allowing omitted fields and configure ORM attribute reading.
```

## 4. Repository
```text
Implement a SQLAlchemy EmployeeRepository with create, get_by_id,
get_all, update and delete. Commit writes, refresh where appropriate,
rollback failed transactions, and keep business rules out of repository.
```

## 5. Service
```text
Implement EmployeeService. Enforce employee existence for retrieve,
update and delete. Detect duplicate email and raise domain exceptions.
Use repository abstraction and type hints.
```

## 6. Router
```text
Implement FastAPI CRUD routes using Depends(get_db), service and
repository wiring. POST 201, GET/PUT/PATCH 200, DELETE 204,
not found 404, duplicate email 409. Use response models and a
consistent error envelope. Do not expose internal exception details.
```

## 7. Tests
```text
Generate pytest tests using a temporary SQLite database or dependency
override. Test create, list, retrieve, update, partial update, delete,
duplicate email, invalid payload and not-found behavior. Ensure tests
are isolated and do not use the developer's local database file.
```

## 8. Code review
```text
Review this CRUD application for correctness, data integrity, transaction
handling, race conditions, input validation, error handling, security,
maintainability and test coverage. List findings by severity before
proposing changes. Do not claim production readiness.
```
