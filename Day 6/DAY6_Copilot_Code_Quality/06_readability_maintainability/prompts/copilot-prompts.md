# Lab 6 – GitHub Copilot Prompts

Run prompts in sequence. Use Ask for analysis, Edit for focused implementation and Agent for coordinated multi-file work. Review generated changes before accepting them.

## Prompt 1 – Assess code quality
**Suggested mode:** Ask

```text
Review customer_service.py for readability and maintainability. Identify unclear names, magic numbers, Boolean comparison style, conditional complexity, missing type hints, missing docstrings and possible logical risks. Separate style findings from potential behavior defects. Do not modify code.
```

## Prompt 2 – Improve readability
**Suggested mode:** Edit

```text
Improve customer_service.py readability and maintainability. Use meaningful function and variable names, named constants for the existing numeric thresholds and rates, direct Boolean conditions, type hints and a descriptive docstring. Follow PEP 8. Preserve the existing classification behavior for all inputs. Avoid unnecessary classes or abstractions. If the meaning of a parameter is ambiguous, state the assumption.
```

## Prompt 3 – Generate tests and quality checks
**Suggested mode:** Agent

```text
Complete test_customer_service.py with pytest tests for each customer category, bonus enabled and disabled, and values around the HIGH/LOW classification threshold. Recommend and configure suitable lightweight quality checks using Ruff. Do not claim a test or lint check passed unless you execute it.
```

## Verification instruction
Do not treat generated code as verified. Run the commands in the lab README, inspect the diff and record actual results.