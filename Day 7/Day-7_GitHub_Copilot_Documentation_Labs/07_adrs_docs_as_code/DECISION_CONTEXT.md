# Decision Context for ADR Exercise

The supplied teaching service:
- Uses FastAPI for HTTP routing and automatic OpenAPI generation.
- Uses Pydantic request models for input validation.
- Uses Decimal for fee calculations.
- Keeps the fee calculation in the API module for this small teaching example.
- Has no persistent database and no authentication.
- Uses pytest and FastAPI TestClient for automated tests.

Participants must document two decisions evidenced by these facts. They may discuss alternatives, but must label them as considered options for the exercise rather than claiming they were formally rejected historically.
