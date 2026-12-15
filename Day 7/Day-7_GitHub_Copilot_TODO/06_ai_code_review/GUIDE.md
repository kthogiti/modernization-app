# Lab 06 – AI Review, Human Triage and Review Decision

1. Open folder; install requirements; run `pytest -q`. Some failures are intentional in this review exercise.
2. Read `PR_CONTEXT.md`; inspect `src/payment_api.py` and tests. Do not fix defects first.
3. In Copilot Chat attach context, source and tests; execute `prompts/01_ai_review.prompt.md`.
4. Ask Copilot to generate `AI_REVIEW_REPORT.md`; verify every finding/line/evidence.
5. Execute `prompts/02_triage_findings.prompt.md`; generate `AI_REVIEW_TRIAGE.md`.
6. Independently classify every finding as VALID, INVALID or NEEDS_JUDGEMENT.
7. Execute `prompts/03_human_review.prompt.md`; generate `HUMAN_CODE_REVIEW.md`.
8. Add human-only findings, merge blockers, tests and recommendation.
9. Do not merge the deliberately flawed teaching PR.
