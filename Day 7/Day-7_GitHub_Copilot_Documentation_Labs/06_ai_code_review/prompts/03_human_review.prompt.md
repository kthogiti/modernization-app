Act as the accountable human reviewer. Review the PR independently; do not merely restate AI_REVIEW_REPORT.md.

Compare your review with the AI findings. Assess business requirement coverage, operational behavior, auditability, data correctness, API compatibility, observability and release risk. Identify issues AI missed, comments AI got wrong, and questions that need product/security/architecture owners.

Create HUMAN_CODE_REVIEW.md with:
- independent findings and evidence
- AI findings accepted/rejected/deferred with rationale
- merge blockers
- required tests
- questions and owners
- final recommendation: Approve / Request changes / Comment only

Do not claim a test was run unless output exists. Do not approve or merge the PR.
