# Copilot Prompts — Zero-shot Transaction Validator

## Prompt A — Initial zero-shot prompt

Create a Python module named `transaction_validator.py` that validates banking
transactions. Rules: amount must be greater than zero; maximum amount is
INR 1,000,000; amounts above INR 500,000 require manager approval; supported
currencies are INR, USD and EUR. Implement `validate_transaction(transaction)`.
Return a dictionary containing status, message and approval_required. Use type
hints, docstrings, clear validation and no external libraries. Include tests.

## Prompt B — Review and refinement

Review the implementation for boundary values and invalid input. Ensure Boolean
values are not accepted as numeric amounts, the maximum amount is inclusive,
and the approval threshold is strictly greater than INR 500,000. Add pytest tests
for zero, negative, maximum, above-maximum, threshold, unsupported currency,
missing amount and malformed amount. Do not change the stated business rules.

## Prompt C — Explain

Explain the validation flow and list the assumptions made. Do not rewrite the code.
