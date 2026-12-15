# Lab 5 – Duplicate Code Removal and DRY Enforcement
**Suggested time:** 25 minutes

## Scenario
Payment, refund and transfer modules each repeat the same basic validation.

## Step-by-step
1. Run `python main.py`.
2. Inspect the three operation modules and mark repeated logic.
3. Run Prompt 1 in Ask mode.
4. Run Prompt 2 in Agent mode to extract shared validation.
5. Review the new utility module and all imports.
6. Run Prompt 3 to add tests.
7. Run `python -m pytest -v`.

## Learner TODOs
- Identify exact and near-duplicate blocks.
- Extract only genuinely common behavior.
- Keep operation-specific processing separate.
- Test each caller with valid and invalid inputs.
