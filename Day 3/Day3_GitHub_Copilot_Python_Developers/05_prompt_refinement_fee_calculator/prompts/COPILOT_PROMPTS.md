# Copilot Prompts — Prompt Refinement and Iteration

## Iteration 1 — Vague initial prompt

Create a Python function to calculate transaction processing fees.

Observe what Copilot assumes. Do not treat this output as a final solution.

## Iteration 2 — Add business rules

Implement `calculate_transaction_fee(amount, transaction_type)`.
DOMESTIC fee is 0.5%; INTERNATIONAL fee is 1.5%; minimum fee is INR 10;
maximum fee is INR 500. Return the fee.

## Iteration 3 — Add constraints and edge cases

Improve the implementation:
- Reject zero and negative amounts.
- Reject unsupported transaction types.
- Reject Boolean and non-numeric amounts.
- Use Decimal for monetary calculations.
- Reject NaN and infinity.
- Apply minimum and maximum caps.
- Round to two decimal places using ROUND_HALF_UP.
Add pytest tests for boundaries and invalid input.

## Iteration 4 — Test-driven refinement

Run the test suite. For every failure, explain the failing condition, propose the
smallest code change, implement it, and rerun all tests. Do not change the business
rules or unrelated files.
