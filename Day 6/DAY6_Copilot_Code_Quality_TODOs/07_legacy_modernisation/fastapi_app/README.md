# FastAPI Account API

This directory contains a separate FastAPI implementation of the account API.
It does not modify the legacy Flask application or the existing Flask
`modernized_app`.

## Install

From this directory:

```powershell
python -m pip install -r requirements.txt
```

## Test

```powershell
python -m pytest -v
```

## Run locally

```powershell
python -m uvicorn modernized_app.main:app --reload
```

Open `http://127.0.0.1:8000/accounts`.

The Uvicorn development server is for local testing only. Production requires
a production-safe ASGI deployment configuration.

## Intentional behavior changes

- Missing or malformed account JSON returns HTTP 400 with
  `{"error": "Invalid request"}`.
- Missing or malformed deposit JSON returns HTTP 400 with
  `{"error": "Invalid amount"}`.
- Empty or non-string names, invalid balances, and invalid deposit amounts
  return the legacy-style JSON errors with HTTP 400 rather than FastAPI's
  default HTTP 422 response.
- Debug mode is disabled by default.

## Limitations

- Account state is stored in memory and is process-local.
- Restarting the process loses account changes.
- Separate worker processes have separate account state.
- The implementation does not provide durable storage, authentication,
  authorization, concurrency controls, structured logging, monitoring, or
  production deployment configuration.
