# ADR-0001: Use FastAPI for the HTTP API

- Status: Accepted (teaching exercise)
- Date: 2026-12-15

## Context
The service exposes HTTP endpoints and needs request handling and machine-readable API documentation.

## Decision
Use FastAPI, as evidenced by `src/main.py`.

## Alternatives
Flask and Django REST Framework are reasonable alternatives for Python APIs. This exercise does not assert that a formal historical comparison was conducted.

## Consequences
- FastAPI provides route declarations and OpenAPI generation.
- The project follows FastAPI conventions and dependency lifecycle.
- The team must understand framework-specific behavior and keep generated API docs aligned with implementation.

## Validation
Run the API tests and inspect `/openapi.json` and `/docs`.
