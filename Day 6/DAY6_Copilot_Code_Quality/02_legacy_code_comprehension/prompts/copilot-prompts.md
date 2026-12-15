# Lab 2 – GitHub Copilot Prompts

Run prompts in sequence. Use Ask for analysis, Edit for focused implementation and Agent for coordinated multi-file work. Review generated changes before accepting them.

## Prompt 1 – Explain the application
**Suggested mode:** Ask

```text
Explain this Python application as if I am a new developer joining the project. Cover the business purpose, module responsibilities, function-by-function behavior, inputs and outputs, execution flow, function dependencies, calculations and business rules. Identify assumptions, edge cases and risks. Do not modify source code.
```

## Prompt 2 – Generate technical documentation
**Suggested mode:** Ask or Agent

```text
Create LEGACY_APPLICATION_ANALYSIS.md documenting this application. Include purpose, execution flow, function descriptions, input/output contracts, business rules, dependencies, data assumptions, error-handling gaps, testability and known limitations. Base the document only on the code in this folder. Do not change the Python implementation.
```

## Prompt 3 – Dependency and extension analysis
**Suggested mode:** Ask

```text
Analyze function dependencies and coupling in this application. Identify independently testable functions, tightly coupled responsibilities, missing validation and the changes needed to support another account type. Suggest a prioritized improvement plan, but do not modify code.
```

## Verification instruction
Do not treat generated code as verified. Run the commands in the lab README, inspect the diff and record actual results.