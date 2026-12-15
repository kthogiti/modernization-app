# Lab 7 – Legacy Modernisation Lab
**Duration:** 55 minutes

## Scenario
Modernize a small legacy Flask account API. The original application is supplied as the source to analyze. The modernized package contains TODO-only placeholders; Copilot must generate the implementation after prompts are run.

## Step-by-step TODOs
1. Create and activate a virtual environment.
2. Inspect `legacy_app.py` and record the four API endpoints.
3. Attempt dependency installation only after reviewing the old dependency pin. If installation fails, record the failure; do not force an incompatible install.
4. Run Prompt 1 in Ask mode for an assessment.
5. Run Prompt 2 in Ask mode for a modernization plan.
6. Verify the chosen Flask release against official Flask documentation and Python compatibility.
7. Update requirements only after that review and install them.
8. Run Prompt 3 in Agent mode to generate the modular application.
9. Run Prompt 4 to review validation, error handling and configuration.
10. Run Prompt 5 to generate regression tests.
11. Run `python -m pytest -v`.
12. Start the generated application using the documented app-factory command.
13. Manually verify all endpoints.
14. Run Prompt 6 to generate `MODERNISATION_REPORT.md`.
15. Ensure the report records actual results, not assumed success.

## Local run command

From this directory, use PowerShell to configure the application factory and run
the Flask development server:

```powershell
$env:FLASK_APP = "modernized_app:create_app"
$env:FLASK_DEBUG = "0"
python -m flask run
```

The development server is for local testing only. Use a production WSGI server
when deploying the application.

## API contracts to inspect and preserve
- `GET /accounts`
- `POST /accounts`
- `GET /accounts/<account_id>`
- `POST /accounts/<account_id>/deposit`

## Important limitations
The legacy app uses in-memory data. This is for a teaching lab only, not durable production storage. A production system would also require persistence, authentication, authorization, structured logging, concurrency controls, deployment configuration and operational monitoring. Never use Flask's development server/debug mode in production.
