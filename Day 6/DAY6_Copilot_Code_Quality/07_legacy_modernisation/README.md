# Lab 7 – Legacy Modernisation Lab
**Suggested time:** 55 minutes

## Scenario
Modernize a small legacy Flask account API. The starter is intentionally monolithic, has minimal validation and pins an old Flask version. The original file must remain unchanged so learners can compare behavior.

## Project structure
- `legacy_app.py`: original application.
- `requirements.txt`: deliberately old dependency pin for migration assessment.
- `modernized_app/`: target package; learners generate implementation here.
- `tests/`: target regression tests.
- `prompts/copilot-prompts.md`: staged modernization prompts.

## Step-by-step
1. Create and activate a virtual environment.
2. Install the legacy dependency only if compatible with your environment; if installation fails, record the failure and proceed with a compatibility assessment rather than forcing an unsafe install.
3. Run the original application using `python legacy_app.py` if the dependency installs.
4. Inspect the routes and sample data. Record API contracts and baseline behavior.
5. Run Prompt 1 in Ask mode for a modernization assessment.
6. Run Prompt 2 in Ask mode to plan the migration.
7. Check official Flask release notes and installation guidance before choosing a supported version compatible with Python 3.12.
8. Update the dependency file only after reviewing compatibility. Install with `python -m pip install -r requirements.txt`.
9. Run Prompt 3 in Agent mode to generate the modular application. Keep `legacy_app.py` unchanged.
10. Run Prompt 4 to review modern Python and Flask practices.
11. Run Prompt 5 to generate regression tests using Flask's test client.
12. Run `python -m pytest -v`.
13. Start the modernized app using the documented app-factory command and manually test endpoints.
14. Run Prompt 6 to create the modernization report. Ensure it reports actual test results.

## API contracts to preserve
- `GET /accounts`
- `POST /accounts`
- `GET /accounts/<account_id>`
- `POST /accounts/<account_id>/deposit`

The starter stores data in memory. This is suitable only for a teaching exercise; it is not durable production storage.

## Learner TODOs
- Capture baseline status codes and JSON response structures.
- Identify security, validation, configuration and architecture risks.
- Select a supported Flask version using official documentation.
- Separate routes, services and validators.
- Test success and failure paths.
- Document remaining production gaps such as persistence, authentication, authorization, logging, concurrency and deployment configuration.

## Important
Do not run the Flask development server with debug enabled in production. Do not treat a dependency version recommended by AI as authoritative; verify compatibility and security status from official project documentation.
