# Lab 5 – Copilot Prompts

**Important:** The implementation is intentionally not included in this package. Run these prompts in VS Code so Copilot generates the requested code or documentation during the exercise.

## Prompt 1 – Identify duplicate logic
**Copilot mode:** Ask

```text
Analyze all Python files in this folder. Identify exact and near-duplicate logic, common validation rules, reuse opportunities and risks of centralizing the code. Recommend a minimal module structure. Do not modify files.
```

## Prompt 2 – Generate shared validation and update callers
**Copilot mode:** Agent

```text
Refactor the project to remove duplicated transaction validation. Generate transaction_utils.py with a reusable validation function. Update payment.py, refund.py and fund_transfer.py to call it. Keep operation-specific processing separate, preserve existing public function names and observable behavior, add type hints and docstrings, and update imports. Avoid unnecessary abstractions.
```

## Prompt 3 – Generate tests
**Copilot mode:** Agent

```text
Generate test_operations.py with pytest tests for valid and invalid payment, refund and transfer operations. Verify shared validation is consistently applied by every module. Identify remaining duplicated logic. Run tests if possible and report actual results.
```
