# Demo 04 – Prompting Checklist and Five Methods

## Goal
Use a repeatable prompting checklist to generate methods of increasing complexity and score each result.

## Seven-point checklist
1. Objective / role
2. Inputs and types
3. Expected output
4. Business rules
5. Edge cases
6. Technical constraints
7. Validation / tests

## Step-by-step
1. Open `methods.py`.
2. For each TODO method, copy the corresponding prompt from `COPILOT_PROMPTS.md` into Copilot Chat.
3. Ask Copilot to implement only that method.
4. Review and run `python -m pytest -q`.
5. Score each result using `SCORING_RUBRIC.md`.
6. Record one improvement prompt for any method scoring below 7/10.

## Scoring
Each criterion is scored 0–2: correctness, validation, edge cases, readability/type hints, testability/maintainability. Maximum 10.
