# Lab 3 – Refactoring Techniques with Copilot
**Suggested time:** 40 minutes

## Scenario
A payment processor combines validation, fee calculation, status determination and message generation in one function.

## Step-by-step
1. Run `python main.py` to capture baseline output.
2. Run Prompt 1 in Ask mode to identify code smells.
3. Discuss Extract Method, constants, guard clauses and separation of concerns.
4. Run Prompt 2 in Edit mode.
5. Review each extracted function and the diff.
6. Run Prompt 3 to create regression tests.
7. Run `python -m pytest -v`.

## Learner TODOs
- Identify at least four code smells.
- Refactor without intentionally changing business behavior.
- Test fee boundaries and approval threshold.
- Compare pre- and post-refactor outputs.
