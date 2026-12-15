# Lab 3 – GitHub Copilot Prompts

Run prompts in sequence. Use Ask for analysis, Edit for focused implementation and Agent for coordinated multi-file work. Review generated changes before accepting them.

## Prompt 1 – Identify code smells
**Suggested mode:** Ask

```text
Review payment_processor.py and identify code smells and refactoring opportunities: long function, mixed responsibilities, magic numbers, repeated conditions, naming, coupling and testability. Map each issue to a suitable refactoring technique. Do not modify code.
```

## Prompt 2 – Refactor while preserving behavior
**Suggested mode:** Edit

```text
Refactor payment_processor.py using clean Python practices. Extract validation, fee calculation, status determination and message generation into focused functions. Replace magic numbers with named constants, add type hints and docstrings, and use guard clauses where suitable. Preserve the current business rules, function name and output dictionary structure. Do not add external dependencies.
```

## Prompt 3 – Generate and run regression tests
**Suggested mode:** Agent

```text
Compare the original behavior described by the starter implementation with the refactored implementation. Complete test_payment_processor.py with pytest tests for valid payments, invalid amount, unsupported currency, regular and premium customers, fee boundaries, approval threshold and output structure. Run the tests if terminal execution is available and report actual results. Do not change business rules merely to make tests pass.
```

## Verification instruction
Do not treat generated code as verified. Run the commands in the lab README, inspect the diff and record actual results.