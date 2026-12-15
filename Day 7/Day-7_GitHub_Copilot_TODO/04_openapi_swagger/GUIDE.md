# Lab 04 – OpenAPI, Swagger UI and Contract Validation

1. Install requirements and run baseline `pytest -q`.
2. Start `uvicorn src.main:app --reload`.
3. Open `/docs`, `/redoc`, `/openapi.json`.
4. Inspect `src/main.py` and tests.
5. Execute `prompts/01_openapi_annotations.prompt.md`; ask Copilot to replace TODO metadata with accurate descriptions, tags, examples and response docs only.
6. Save schema: `curl.exe http://127.0.0.1:8000/openapi.json -o openapi.json` (Windows); use `curl` on macOS/Linux.
7. Execute `prompts/02_validate_openapi.prompt.md`; generate `OPENAPI_VALIDATION_REPORT.md`.
8. Test valid and invalid requests through Swagger UI and compare actual behavior with schema.
9. Run tests and record evidence.

Do not change business logic during documentation work.
