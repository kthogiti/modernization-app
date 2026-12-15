# Demo 03 — Chain-of-thought-style structured prompting and task decomposition

## Goal
Teach learners to request a concise plan, assumptions, design decisions and
acceptance criteria, then implement the application in small verifiable tasks.
Do not ask Copilot to reveal private internal reasoning; request a brief rationale
and observable implementation plan.

## Steps

1. Open this folder in VS Code and set up the virtual environment.
2. Submit Prompt A. Do not ask Copilot to write code yet.
3. Review the proposed modules and dependencies.
4. Submit Prompt B and implement the model.
5. Submit Prompt C and implement validation.
6. Submit Prompt D and implement risk/approval logic.
7. Submit Prompt E to review integration.
8. Run:
   ```bash
   python main.py
   python -m pytest -q
   ```
9. Ask Copilot to explain one design choice briefly and identify its tests.

## Expected output
The sample transaction of INR 250,000 should be classified as HIGH and
`PENDING_APPROVAL`.

## note
The exercise demonstrates structured, verifiable reasoning summaries—not a
request for hidden chain-of-thought.
