# ADR-0002: Use Pydantic Request Models

- Status: Accepted (teaching exercise)
- Date: 2026-12-15

## Context
Incoming payment requests require typed fields and validation constraints.

## Decision
Use Pydantic models for request validation, as evidenced by `PaymentRequest` in `src/main.py`.

## Alternatives
Manual validation and other schema-validation libraries are possible alternatives. This exercise does not claim a formal historical evaluation.

## Consequences
- Field types and constraints are declared alongside the request schema.
- FastAPI can expose the schema in OpenAPI.
- Developers must keep model constraints and business validation requirements aligned.

## Validation
Test missing, malformed, out-of-range and valid inputs; inspect the generated OpenAPI schema.
