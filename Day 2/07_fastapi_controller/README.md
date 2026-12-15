# Demo 07 – Annotated FastAPI REST Controller

## Goal
Create request validation, REST endpoints, correct status codes and a consistent error envelope.

## Setup
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
```

## Run
```bash
uvicorn main:app --reload
```
Open `http://127.0.0.1:8000/docs`.

## Step-by-step
1. Inspect `schemas.py` and its Pydantic constraints.
2. Inspect `main.py` and the request validation exception handler.
3. Run the API.
4. Use Swagger UI to create, list, retrieve, update and delete an in-memory employee.
5. Submit invalid email and negative salary to observe validation errors.
6. Request an unknown ID to observe the 404 error envelope.
7. Use the prompts to ask Copilot to add a PATCH endpoint or pagination.

## Note
This controller uses an in-memory dictionary to keep the focus on API contracts and HTTP behavior. The next project adds persistent SQLite storage.
