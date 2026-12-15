# Lab 01 – Repository Documentation Audit

## Step 1: Baseline
1. Open this folder in VS Code.
2. Create/activate a venv; install `requirements.txt`.
3. Run `pytest -q`.
4. Inspect `src/payment_service.py`, tests, README and repository tree.

## Step 2: TODO – Generate audit
1. Open Copilot Chat (Ask for analysis; Agent mode may create files).
2. Open `prompts/01_audit_repository.prompt.md`, copy it into Chat.
3. Ask Copilot to inspect the workspace and create `DOCUMENTATION_AUDIT.md`.
4. Verify every finding against source/tests. Reject invented features or endpoints.

## Step 3: TODO – Generate prioritised plan
1. Execute `prompts/02_prioritise_gaps.prompt.md`.
2. Ask Copilot to create `DOCUMENTATION_PLAN.md`.
3. Check priorities and measurable acceptance criteria.

## Outputs generated during class
`DOCUMENTATION_AUDIT.md` and `DOCUMENTATION_PLAN.md`. These are not pre-supplied.
