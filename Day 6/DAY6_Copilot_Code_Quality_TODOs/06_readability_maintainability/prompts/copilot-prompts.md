# Lab 6 – Copilot Prompts

**Important:** The implementation is intentionally not included in this package. Run these prompts in VS Code so Copilot generates the requested code or documentation during the exercise.

## Prompt 1 – Assess code quality
**Copilot mode:** Ask

```text
Review customer_service.py for readability and maintainability. Identify unclear names, magic numbers, Boolean comparison style, conditional complexity, missing type hints, missing docstrings and possible logical risks. Separate style findings from behavior defects. Do not modify code.
```

## Prompt 2 – Generate readable implementation
**Copilot mode:** Edit

```text
Improve customer_service.py readability and maintainability. Use meaningful function and variable names, named constants for existing numeric thresholds and rates, direct Boolean conditions, type hints and a descriptive docstring. Follow PEP 8. Preserve the existing classification behavior for all inputs. Avoid unnecessary classes or abstractions. Modify only this file and explain changes.
```

## Prompt 3 – Generate tests and quality checks
**Copilot mode:** Agent

```text
Generate test_customer_service.py with pytest tests for each customer category, bonus enabled and disabled, and values around the HIGH/LOW classification threshold. Ensure tests capture the starter behavior. Recommend and configure suitable lightweight checks using Ruff. Do not claim a test or lint check passed unless executed.
```
