# Lab 5 – Duplicate Code Removal and DRY Enforcement
**Duration:** 25 minutes

## Scenario
Payment, refund and transfer modules repeat the same validation logic.

## TODOs
1. Run `python main.py`.
2. Inspect all three modules and mark duplicated statements.
3. Run Prompt 1 in Ask mode.
4. Run Prompt 2 in Agent mode to generate a shared utility and update callers.
5. Inspect the diff and imports.
6. Run Prompt 3 in Agent mode to generate tests.
7. Run `python -m pytest -v`.

The shared utility implementation and completed tests are not included; Copilot generates them after prompt execution.
