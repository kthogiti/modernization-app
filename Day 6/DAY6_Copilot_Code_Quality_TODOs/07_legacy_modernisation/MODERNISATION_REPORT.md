# Legacy to Modernized Flask Application Report

## Scope

This report compares the supplied `legacy_app.py` with the generated
`modernized_app` package. The legacy file was not modified.

## Before: legacy architecture

- A module-global `Flask` application was created.
- Account state was stored in a module-global Python list.
- Route functions contained request parsing, validation, business behavior,
  storage mutation, and response creation.
- The application enabled debug mode when run directly.
- JSON parsing and validation relied on direct dictionary access.
- No application factory or dependency injection was used.
- No automated account API tests were present.

## After: modernized architecture

- `modernized_app.create_app()` is an application factory.
- `modernized_app/routes.py` contains HTTP route definitions.
- `modernized_app/services.py` contains account business operations and
  resettable in-memory storage.
- `modernized_app/validators.py` contains reusable request validation.
- `modernized_app/__init__.py` creates the app, applies configuration,
  creates isolated state, and registers the account blueprint.
- `tests/test_accounts.py` uses Flask's test client and the application factory.

## Generated or changed files

- `modernized_app/__init__.py`
- `modernized_app/routes.py`
- `modernized_app/services.py`
- `modernized_app/validators.py`
- `tests/test_accounts.py`
- `requirements.txt`
- `README.md`
- `MODERNISATION_REPORT.md`

`legacy_app.py` remained unchanged.

## Route and contract verification

The following four routes were verified through `flask routes`:

| Method | Route | Purpose |
|---|---|---|
| GET | `/accounts` | Return all accounts |
| POST | `/accounts` | Create an account |
| GET | `/accounts/<int:account_id>` | Return one account |
| POST | `/accounts/<int:account_id>/deposit` | Deposit into an account |

The route names and HTTP methods were preserved.

### Preserved response behavior

- `GET /accounts` returns a JSON list with HTTP 200.
- `POST /accounts` returns the created account with HTTP 201.
- `GET /accounts/<account_id>` returns an account with HTTP 200.
- Unknown account lookup returns `{"error": "Account not found"}` with HTTP 404.
- A valid deposit returns the updated account with HTTP 200.
- An unknown deposit account returns `{"error": "Account not found"}` with HTTP 404.

## Business behavior

The initial accounts remain:

- Account 101: John, balance 50000
- Account 102: David, balance 25000

Account creation continues to allocate the next ID from the current maximum
account ID. A valid deposit increases the selected account's balance.

The modernized store returns copies of account data and has an explicit
`reset()` operation. Each application factory call creates its own store,
which makes tests independent and prevents test state from leaking between
application instances.

## Dependency changes and compatibility evidence

The original requirement was:

```text
Flask==1.1.2
```

It was replaced with:

```text
Flask==3.1.3
```

### Evidence

- An isolated Python 3.15.2 environment was created.
- Flask 1.1.2 was installed with its resolved dependencies.
- Importing the modernized application with Flask 1.1.2 failed:
  `ImportError: cannot import name 'escape' from 'jinja2'`.
- The resolved Jinja2 version was 3.1.6.
- Flask 3.1.3 was installed in the same isolated environment.
- The application imported successfully and endpoint smoke checks passed.
- `python -m pip check` reported `No broken requirements found`.
- The requirement file was then updated to Flask 3.1.3.

This evidence establishes that the old Flask/Jinja2 combination was not
runtime-compatible in the tested Python 3.15.2 environment. It does not
represent an exhaustive compatibility test across every supported platform.

## Error handling and validation changes

The modernized application uses supported Flask request APIs and normalizes
request parsing failures.

### Intentional behavior changes

- Missing or malformed account JSON now returns HTTP 400 with
  `{"error": "Invalid request"}`.
- Missing or malformed deposit JSON now returns HTTP 400 with
  `{"error": "Invalid amount"}`.
- Non-JSON request content is rejected with a JSON error response.
- Empty or non-string names are rejected.
- Boolean, string, `NaN`, and infinite balances are rejected.
- Negative balances are rejected.
- Boolean, string, `NaN`, infinite, zero, and negative deposit amounts are
  rejected.
- Debug mode is explicitly disabled by default.
- Configuration can be overridden by `ACCOUNT_API_*` environment variables
  and by the application factory's configuration mapping.

These changes make malformed input predictable without changing the valid
endpoint contracts.

## Actual test results

The following command was executed in the isolated environment:

```text
python -m pytest -v tests/test_accounts.py
```

Actual result:

```text
26 passed in 0.39s
```

The tests cover:

- Initial `GET /accounts` response
- Successful and missing `GET /accounts/<account_id>`
- Successful account creation
- Missing fields and invalid account creation values
- Missing, malformed, and non-JSON account requests
- Valid deposits
- Invalid deposit values
- Missing and malformed deposit requests
- Unknown account errors
- Exact JSON response structures
- Debug-mode default
- Resettable account state

No test result is inferred or assumed; the suite was executed.

## Remaining technical debt

- Account state remains in memory and is not durable.
- State is process-local. Multiple application processes do not share account
  data.
- The in-memory store has no concurrency controls.
- Account IDs are derived from the current maximum ID rather than a durable
  sequence.
- There is no authentication or authorization.
- No database transaction or persistence boundary exists.
- No structured logging, metrics, tracing, or health/readiness endpoints exist.
- No request-size limit is configured.
- No production WSGI server configuration is included.
- The test suite does not cover persistence, concurrency, authentication,
  authorization, or deployment behavior.

## Production-readiness recommendations

1. Replace the in-memory store with durable storage.
2. Add database transactions and concurrency controls for deposits.
3. Add authentication and authorization for account access and deposits.
4. Use a production WSGI server; do not use Flask's development server.
5. Keep debug mode disabled in production.
6. Configure secrets and environment-specific settings outside source code.
7. Add request-size limits and consistent application-level error handlers.
8. Add structured logging, monitoring, alerting, and health/readiness checks.
9. Add deployment and rollback procedures.
10. Run load, concurrency, security, and integration tests before production.

## Development-server limitation

The documented `python -m flask run` command is for local development and
testing only. Flask's development server and debugger are not designed for
production security, stability, or efficiency. A production deployment must
use a dedicated WSGI server and a production-safe configuration.

## In-memory storage limitation

The modernized application still uses in-memory storage. Restarting the process
loses account changes, and separate worker processes have separate copies of
the data. The implementation is suitable for this teaching lab, not durable
production account storage.
