# Repository Coding Standards

## Technology
- Use Python 3.12-compatible syntax.
- Prefer the standard library unless a dependency is justified.
- Use pytest for tests.

## Code quality
- Follow PEP 8.
- Add type hints to public functions.
- Add useful docstrings.
- Use descriptive names and constants for business thresholds.
- Avoid duplicated business logic.

## Architecture
- Keep models, validation, services and persistence separate.
- Keep business rules out of the command-line entry point.
- Reuse existing modules and public interfaces.

## Error handling and security
- Raise or handle meaningful exceptions.
- Do not silently swallow errors.
- Never hardcode credentials.
- Do not log real account numbers or sensitive customer information.

## Tests
- Use pytest and Arrange/Act/Assert.
- Include positive, negative and boundary tests.
