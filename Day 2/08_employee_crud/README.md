# Demo 08 – Complete Employee CRUD API (FastAPI + SQLAlchemy + SQLite)

## Goal
Build and run a complete layered CRUD slice across router, service, repository, ORM model and database.

## Architecture
Client → FastAPI Router → Service → Repository → SQLAlchemy → SQLite

## Setup
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
```

## Run
From this folder:
```bash
uvicorn app.main:app --reload
```
Open Swagger UI: `http://127.0.0.1:8000/docs`

## Step-by-step execution
1. Inspect `app/database.py`: engine, session factory and DB dependency.
2. Inspect `app/models/employee.py`: SQLAlchemy 2.x ORM model.
3. Inspect `app/schemas/employee.py`: request and response contracts.
4. Inspect `app/repositories/employee_repository.py`: persistence operations.
5. Inspect `app/services/employee_service.py`: business rules and not-found behavior.
6. Inspect `app/routers/employee_router.py`: HTTP endpoints and dependency wiring.
7. Start the app and use Swagger UI to perform all CRUD operations.
8. Create an employee with the sample payload below.
9. Try duplicate email, invalid email, negative salary and unknown employee ID.
10. Run the automated tests.

## Sample create payload
```json
{
  "name": "John Smith",
  "email": "john@example.com",
  "salary": "75000.00",
  "department": "Engineering"
}
```

## Endpoints
| Method | Path | Expected |
|---|---|---|
| POST | `/api/v1/employees` | 201 |
| GET | `/api/v1/employees` | 200 |
| GET | `/api/v1/employees/{id}` | 200 or 404 |
| PUT | `/api/v1/employees/{id}` | 200 or 404 |
| PATCH | `/api/v1/employees/{id}` | 200 or 404 |
| DELETE | `/api/v1/employees/{id}` | 204 or 404 |

## Database
SQLite file `employees.db` is created in the current working directory on first run. It is a local training database. Delete the file to reset the exercise after stopping the server.

## Run tests
```bash
python -m pytest -v
```

## Copilot learning challenge
Use `COPILOT_PROMPTS.md` to ask Copilot to:
- Explain the data flow across layers.
- Add pagination to list employees.
- Add a department filter.
- Generate additional tests.
- Review transaction handling and security considerations.

## Production considerations
This training project intentionally keeps authentication, authorization, migrations, structured logging, rate limiting, secrets management and deployment configuration out of scope. Add these controls and review the threat model before any production use. For schema evolution, use Alembic rather than relying on `create_all`.
