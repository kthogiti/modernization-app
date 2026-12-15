# Lab 7 – Copilot Prompts

**Important:** The implementation is intentionally not included in this package. Run these prompts in VS Code so Copilot generates the requested code or documentation during the exercise.

## Prompt 1 – Assess legacy application
**Copilot mode:** Ask

```text
Act as a senior Python and Flask architect. Analyze legacy_app.py and requirements.txt. Assess architecture, API contracts, business behavior, dependency age and compatibility, validation, error handling, security, testability and production risks. Distinguish confirmed issues from items requiring verification. Do not modify files. Present prioritized findings. Provide your confidence level for each finding
```

## Prompt 2 – Prepare modernization plan
**Copilot mode:** Ask

```text
Prepare a phased modernization plan covering dependency compatibility, application factory, route/service/validator separation, validation and error handling, automated tests, regression verification and production readiness. Identify dependencies and rollback considerations. Do not modify code. Do not guess framework compatibility; identify what must be checked in official Flask documentation.
```

## Prompt 3 – Generate modular Flask application
**Copilot mode:** Agent

```text
Generate the implementation in modernized_app. Implement create_app in __init__.py, API routes in routes.py, account business logic in services.py and reusable request validation in validators.py. Preserve the four existing endpoints and response contracts where appropriate. Use type hints, docstrings and clear error handling. Keep in-memory state isolated and resettable for tests. Do not add unnecessary dependencies. Keep legacy_app.py unchanged. Add a documented local run command.
```

## Prompt 4 – Improve validation and configuration
**Copilot mode:** Agent

```text
Review the generated Flask application. Improve JSON request parsing and validation, handle missing and malformed JSON safely, validate names and numeric balances/amounts, avoid hardcoded production configuration and keep debug mode disabled by default. Use supported Flask APIs and modern Python practices. Preserve API contracts where possible and explain any intentional behavior changes. Do not modify legacy_app.py.
```

## Prompt 5 – Generate regression tests
**Copilot mode:** Agent

```text
Generate tests/test_accounts.py using pytest and Flask's test client with the application factory. Cover GET and POST /accounts, GET /accounts/<account_id>, and POST /accounts/<account_id>/deposit. Include success cases, malformed or missing fields, invalid balances and deposit amounts, account not found, status codes and JSON response structure. Ensure state is reset between tests and tests do not depend on execution order. Run tests if possible and report actual results.
```

## Prompt 6 – Generate modernization report
**Copilot mode:** Agent

```text
Compare legacy_app.py with the modernized application. Verify routes, response contracts, business behavior, dependency compatibility, error handling, tests and remaining risks. Create MODERNISATION_REPORT.md with before/after architecture, files generated, dependency changes and evidence, actual test results, behavior changes, unresolved technical debt and production-readiness recommendations. Do not claim tests passed unless they were executed. Mention in-memory storage and development-server limitations.
```
