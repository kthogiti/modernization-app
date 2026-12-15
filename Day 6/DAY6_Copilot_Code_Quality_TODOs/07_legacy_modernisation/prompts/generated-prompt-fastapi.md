Act as a senior Python and FastAPI architect.

Create a separate FastAPI implementation under ./fastapi_app. Use the existing MODERNISATION_REPORT.md, legacy_app.py, and current Flask modernized_app as behavioral references. Do not modify legacy_app.py or the existing Flask modernized_app.

Goal:
Implement the account API with FastAPI while preserving the four existing endpoint contracts where appropriate.

Required structure:
- ./fastapi_app/modernized_app/__init__.py
- ./fastapi_app/modernized_app/main.py
- ./fastapi_app/modernized_app/routes.py
- ./fastapi_app/modernized_app/services.py
- ./fastapi_app/modernized_app/schemas.py
- ./fastapi_app/tests/test_accounts.py
- ./fastapi_app/requirements.txt
- ./fastapi_app/README.md

Implementation requirements:

1. Application factory
- Implement create_app() in modernized_app/__init__.py.
- Return a configured FastAPI application.
- Keep debug disabled by default.
- Avoid hardcoded production configuration.
- Allow test configuration or injected state where useful.
- Do not use module-global mutable account data.

2. Preserve endpoints
- GET /accounts -> 200, JSON list of accounts
- POST /accounts -> 201, created account JSON
- GET /accounts/{account_id} -> 200, account JSON
- POST /accounts/{account_id}/deposit -> 200, updated account JSON
- Unknown accounts -> 404 with {"error": "Account not found"}

3. Preserve response contracts
- Account JSON fields: id, name, balance
- POST /accounts success: {"id": ..., "name": ..., "balance": ...}
- Existing valid endpoint status codes and JSON shapes should remain unchanged.

4. Validation
- Require name for account creation.
- Require balance for account creation.
- Reject empty or non-string names.
- Reject negative balances.
- Reject booleans, strings, NaN, and infinite numeric values.
- Require amount for deposits.
- Reject zero or negative deposits.
- Reject booleans, strings, NaN, and infinite numeric values.
- Preserve existing error messages where possible:
  - {"error": "Invalid request"}
  - {"error": "Name required"}
  - {"error": "Balance required"}
  - {"error": "Invalid balance"}
  - {"error": "Invalid amount"}
  - {"error": "Account not found"}

5. JSON parsing and error handling
- Safely handle missing, malformed, or non-JSON request bodies.
- Do not expose internal exceptions or stack traces.
- Return consistent JSON error responses.
- Prefer HTTP 400 for the existing account API validation behavior rather than FastAPI's default 422, unless an intentional contract change is documented.
- Use supported FastAPI/Pydantic APIs and modern Python type hints.

6. Architecture
- routes.py: HTTP routing and response handling only.
- schemas.py: Pydantic request and response models.
- services.py: account business logic and storage abstraction.
- __init__.py: application factory and dependency wiring.
- main.py: expose create_app for Uvicorn or provide a clear factory entry point.

7. In-memory state
- Keep the account state in memory for this teaching implementation.
- Create isolated state per application instance.
- Provide reset() to restore initial accounts.
- Do not allow tests to depend on execution order.
- Document that state is process-local and not durable.

8. Dependencies
- Add only dependencies required for the FastAPI application and tests.
- Verify the selected FastAPI, Pydantic, Uvicorn, pytest, and HTTPX versions against the current Python runtime.
- Do not guess compatibility.
- Use a clean environment to verify installation and imports.
- Do not add Flask as a runtime dependency.

9. Tests
- Generate pytest tests using FastAPI's test client or an async ASGI client.
- Create a fresh application and reset state before each test.
- Cover:
  - GET /accounts success
  - POST /accounts success
  - POST /accounts missing fields
  - Invalid names and balances
  - Missing, malformed, and non-JSON account requests
  - GET /accounts/{account_id} success
  - GET /accounts/{account_id} unknown account
  - POST /accounts/{account_id}/deposit success
  - Invalid deposit amounts
  - Missing and malformed deposit requests
  - Unknown account on deposit
  - Exact status codes and JSON structures
  - Debug disabled by default
  - State reset behavior
- Tests must not depend on execution order.

10. Documentation
- Add a README with:
  - Installation command
  - Test command
  - Uvicorn factory command
  - Example endpoint URL
  - Development-server limitation
  - In-memory storage limitation
  - Any intentional behavior changes

11. Verification
- Run the tests in a clean environment.
- Run a route/table verification.
- Run dependency integrity checks if available.
- Report actual command output.
- Do not claim tests passed unless they were executed.
- Explain any unresolved production risks, including persistence, authentication, authorization, concurrency, logging, monitoring, and production deployment.

Do not modify any files outside ./fastapi_app except where explicitly requested. Keep the implementation focused and avoid unnecessary abstractions.