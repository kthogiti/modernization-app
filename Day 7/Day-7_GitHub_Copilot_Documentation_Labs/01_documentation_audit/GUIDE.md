# Lab 01 – Documentation Audit

## Objective
Audit the supplied Python repository, classify gaps and produce a prioritised documentation plan.

## Files
- `src/payment_service.py` – deliberately under-documented but runnable service.
- `tests/test_payment_service.py` – tests describing observable behavior.
- `README.md` – deliberately minimal baseline.
- `prompts/01_audit_repository.prompt.md`
- `prompts/02_prioritise_gaps.prompt.md`

## Step-by-step in VS Code

1. Open `01_documentation_audit` as the workspace folder.
2. Create and activate a virtual environment; install `requirements.txt`.
3. Run `pytest -q` to establish that the baseline implementation works.
4. Open Copilot Chat. Use Ask mode for inspection; use Agent mode only if you want Copilot to create the report files.
5. Open `src/payment_service.py` and the tests as context.
6. Paste `prompts/01_audit_repository.prompt.md`.
7. Inspect the evidence for every finding. Reject claims that are not supported by files.
8. Paste `prompts/02_prioritise_gaps.prompt.md`.
9. Ask Copilot to create `DOCUMENTATION_AUDIT.md` and `DOCUMENTATION_PLAN.md`.
10. Review priorities. A missing install/run instruction is usually more urgent than a missing internal comment.

## Expected outputs
- `DOCUMENTATION_AUDIT.md`
- `DOCUMENTATION_PLAN.md`

## Acceptance checklist
- [ ] All public functions/classes reviewed.
- [ ] Setup and execution steps assessed.
- [ ] Configuration and error behavior assessed.
- [ ] API and test documentation assessed.
- [ ] Each gap has evidence, impact, priority and proposed action.
- [ ] No invented capabilities or endpoints.
