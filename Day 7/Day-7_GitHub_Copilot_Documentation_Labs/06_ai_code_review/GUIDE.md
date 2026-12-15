# Lab 06 – AI-Assisted Code Review and Human Triage

## Objective
Review a deliberately flawed pull-request change set, classify every AI finding as Valid, Invalid or Needs Judgement, and write a human review that adds context beyond AI.

## Repository scenario
This folder represents a feature branch proposing payment processing changes. `src/payment_api.py` contains intentionally reviewable defects for training. The exercise is a review lab, not production-ready payment software.

## Step-by-step

1. Open this folder in VS Code.
2. Create/activate venv; install requirements.
3. Run `pytest -q` and inspect failures. This is intentional: the review should identify why.
4. Read `PR_CONTEXT.md` and inspect `git diff` if using a Git branch.
5. Open Copilot Chat; attach changed files and relevant tests.
6. Paste `prompts/01_ai_review.prompt.md`.
7. Ask Copilot to produce `AI_REVIEW_REPORT.md` with file/line evidence and severity.
8. Independently verify every finding against code, tests and stated requirements.
9. Use `prompts/02_triage_findings.prompt.md` to create `AI_REVIEW_TRIAGE.md`.
10. Ensure every AI finding has exactly one classification: VALID, INVALID or NEEDS_JUDGEMENT.
11. Use `prompts/03_human_review.prompt.md` to write `HUMAN_CODE_REVIEW.md`.
12. Include missed business/operational risks and a merge recommendation.
13. Do not merge this deliberately flawed sample.

## Triage rules
- VALID: reproducible or directly proven by implementation/requirements.
- INVALID: contradicts the code or reports a non-issue.
- NEEDS_JUDGEMENT: cannot be decided without product, operational, policy or architecture context.

## Acceptance
- [ ] Every finding has ID, location, severity and evidence.
- [ ] Every finding classified once.
- [ ] Invalid findings have a reason.
- [ ] Needs-judgement findings state missing context and owner/action.
- [ ] Human review includes at least one independent assessment.
- [ ] Merge blockers are explicit.
