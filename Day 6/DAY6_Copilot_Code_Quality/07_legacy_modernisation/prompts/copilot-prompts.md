# Lab 7 – GitHub Copilot Prompts

Run prompts in sequence. Use Ask for analysis, Edit for focused implementation and Agent for coordinated multi-file work. Review generated changes before accepting them.

## Prompt 1 – Assess legacy application
**Suggested mode:** Ask

```text
You are a senior Python and Flask application architect. Analyze legacy_app.py and requirements.txt. Assess architecture, API contracts, business behavior, dependency age and compatibility, input validation, error handling, security, testability and production risks. Distinguish confirmed issues from risks that need verification. Do not modify files. Present prioritized findings.
```

## Prompt 2 – Prepare modernization plan
**Suggested mode:** Ask

```text
Based on the assessment, prepare a phased modernization plan: dependency compatibility, application factory, route/service/validator separation, input validation and errors, automated tests, regression verification and production-readiness review. Identify dependencies and rollback considerations. Do not modify code. Verify framework-version recommendations against official Flask documentation rather than guessing.
```

## Prompt 3 – Generate modular Flask application
**Suggested mode:** Agent

```text
Generate a modular Flask application in modernized_app while keeping legacy_app.py unchanged. Implement create_app in __init__.py, routes in routes.py, account business logic in services.py and reusable request validation in validators.py. Preserve the four existing routes and their response contracts where valid. Use type hints, docstrings and clear error handling. Keep the in-memory store isolated and resettable for tests. Do not add unnecessary dependencies. Include a clear local run command.
```

## Prompt 4 – Modernize implementation practices
**Suggested mode:** Agent

```text
Review the generated Flask application. Improve request parsing and validation, handle missing and malformed JSON safely, validate names and numeric balances/amounts, avoid hardcoded production configuration, and keep debug mode disabled by default. Use supported Flask APIs and modern Python practices. Preserve API contracts where possible and explain any intentional behavior changes. Do not modify legacy_app.py.
```

## Prompt 5 – Generate regression tests
**Suggested mode:** Agent

```text
Generate isolated pytest tests in tests/test_accounts.py using Flask's test client and the application factory. Cover GET and POST /accounts, GET /accounts/<account_id>, and POST /accounts/<account_id>/deposit. Include successful requests, malformed or missing fields, invalid balances and deposit amounts, account not found, status codes and JSON response structure. Ensure test data is reset between tests and tests do not depend on execution order. Run tests if possible and report actual results.
```

## Prompt 6 – Final modernization report
**Suggested mode:** Agent

```text
Compare legacy_app.py with the modernized application. Verify routes, response contracts, business behavior, dependency compatibility, error handling, test coverage and remaining risks. Create MODERNISATION_REPORT.md with before/after architecture, files created, dependency changes and evidence, actual test results, behavior changes, unresolved technical debt and production-readiness recommendations. Do not claim tests passed unless they were executed. Explicitly mention limitations of in-memory storage and the development server.
```

## Verification instruction
Do not treat generated code as verified. Run the commands in the lab README, inspect the diff and record actual results.