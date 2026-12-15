# Copilot Prompts — Few-shot Risk Classifier

## Prompt A — Few-shot prompt

Create a Python function `classify_transaction(amount)`.

Follow these examples:
- Input amount=5000 → LOW
- Input amount=75000 → MEDIUM
- Input amount=250000 → HIGH
- Input amount=750000 → CRITICAL

Infer consistent threshold intervals from the examples, and make the boundaries
explicit in the implementation. Reject zero, negative, Boolean and non-numeric
amounts. Return a string. Add type hints, docstring and pytest tests.

## Prompt B — Boundary clarification

Use these exact inclusive ranges:
- 0 < amount <= 10,000: LOW
- 10,000 < amount <= 100,000: MEDIUM
- 100,000 < amount <= 500,000: HIGH
- amount > 500,000: CRITICAL

Add tests for each lower and upper boundary. Do not infer different thresholds.

## Prompt C — Refactor

Refactor the thresholds into named constants or an ordered configuration while
keeping the public function signature and behaviour unchanged.
