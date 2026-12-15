# Lab 2 – Copilot Prompts

**Important:** The implementation is intentionally not included in this package. Run these prompts in VS Code so Copilot generates the requested code or documentation during the exercise.

## Prompt 1 – Explain application behavior
**Copilot mode:** Ask

```text
Explain this Python application for a developer newly joining the team. Cover business purpose, function-by-function behavior, input/output structures, execution flow, function dependencies, calculations and business rules. Identify assumptions, edge cases and risks. Do not modify source files and do not generate replacement implementation code.
```

## Prompt 2 – Generate legacy analysis document
**Copilot mode:** Agent

```text
Create LEGACY_APPLICATION_ANALYSIS.md in this lab folder. Document purpose, execution flow, function descriptions, input/output contracts, business rules, dependencies, data assumptions, error-handling gaps, testability and known limitations. Base the document only on source code in this folder. Do not modify the Python implementation.
```

## Prompt 3 – Analyze dependencies and extension points
**Copilot mode:** Ask

```text
Analyze function dependencies and coupling. Identify independently testable functions, tightly coupled responsibilities, missing validation and the changes needed to support another account type. Suggest a prioritized improvement plan. Do not modify code.
```
