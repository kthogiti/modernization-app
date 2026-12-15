# Assignment 07 — Employee Leave Management System

## Objective
Build a leave management application using zero-shot, few-shot, structured
prompting, context and iterative refinement.

## Steps
1. Open this folder in VS Code and install the requirements.
2. Read the assignment prompts.
3. Submit Prompt 1 and record Copilot's assumptions.
4. Submit Prompt 2 and compare the output.
5. Before coding, submit Prompt 3 and resolve ambiguities.
6. Implement the agreed requirements.
7. Add tests for entitlement boundary, past dates, invalid date ranges, pending
   approval and repeated applications.
8. Run:
   ```bash
   python main.py
   python -m pytest -q
   ```

## Important ambiguity for learners
The supplied reference uses calendar days as a simplification. The written
business requirement says working days. Learners should identify this mismatch
and improve the reference using an explicit working-day calendar and holiday
policy. The sample is a starting point, not a complete business solution.

## Deliverable
Submit source code, tests, final prompts, assumptions and a one-page evaluation.
