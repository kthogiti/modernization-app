# Lab 3 – Copilot Prompts

**Important:** The implementation is intentionally not included in this package. Run these prompts in VS Code so Copilot generates the requested code or documentation during the exercise.

## Prompt 1 – Identify code smells
**Copilot mode:** Ask

```text
Review payment_processor.py and identify code smells and refactoring opportunities: long function, mixed responsibilities, magic numbers, repeated conditions, naming, coupling and testability. Map each issue to a suitable refactoring technique. Do not modify code.
```

## Prompt 2 – Refactor while preserving behavior
**Copilot mode:** Edit

```text
Refactor payment_processor.py using clean Python practices. Extract validation, fee calculation, status determination and message generation into focused functions. Replace magic numbers with named constants, add type hints and docstrings, and use guard clauses where suitable. Preserve current business rules, the public process_payment function and output dictionary structure. Do not add external dependencies. Explain the changes.
```

## Prompt 3 – Generate regression tests
**Copilot mode:** Agent

```text
Generate test_payment_processor.py with pytest tests for valid payments, invalid amount, unsupported currency, regular and premium customers, fee boundaries, approval threshold and output structure. Preserve the behavior of the starter implementation unless the prompt explicitly identifies a defect. Run tests if possible and report actual results. Do not change business rules just to make tests pass.
```
