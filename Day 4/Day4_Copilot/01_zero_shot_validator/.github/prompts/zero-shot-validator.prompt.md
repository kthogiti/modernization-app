---
name: zero-shot-validator
description: Generate a transaction validator without worked examples.
---

Act as a senior Python developer. Implement the requirements in TODO.md.
Create `transaction_validator.py` with `validate_transaction(transaction)`.
Return status, message and approval_required. Use type hints, docstrings and
clear validation. Reject Boolean, non-numeric, non-finite, zero and negative
amounts. Add pytest tests for normal, invalid and boundary inputs.
Before editing, list files you will create or modify. Do not add unrelated features.
