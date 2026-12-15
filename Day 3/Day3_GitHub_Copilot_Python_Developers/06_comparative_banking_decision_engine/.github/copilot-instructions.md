# Banking Decision Engine — Repository Instructions

- Use Python 3.12-compatible code.
- Use Decimal for all monetary values.
- Use dataclasses for domain models.
- Use type hints and docstrings for public interfaces.
- Keep validation, risk, approval, audit and orchestration responsibilities separate.
- Centralise business thresholds; do not duplicate them.
- Use pytest with positive, negative and boundary tests.
- Never log or expose sensitive account details.
- Do not add external dependencies unless necessary and approved.
- Preserve existing public interfaces unless a change is explicitly required.
