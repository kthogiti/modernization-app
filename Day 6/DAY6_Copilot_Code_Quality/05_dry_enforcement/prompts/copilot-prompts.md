# Lab 5 – GitHub Copilot Prompts

Run prompts in sequence. Use Ask for analysis, Edit for focused implementation and Agent for coordinated multi-file work. Review generated changes before accepting them.

## Prompt 1 – Find duplicated logic
**Suggested mode:** Ask

```text
Analyze all Python files in this folder. Identify exact and near-duplicate logic, common validation rules, opportunities for reuse and risks of centralizing the code. Recommend a minimal module structure. Do not modify files.
```

## Prompt 2 – Extract common validation
**Suggested mode:** Agent

```text
Refactor the project to remove duplicated transaction validation. Create transaction_utils.py with a reusable validation function. Reuse it from payment.py, refund.py and fund_transfer.py. Keep operation-specific processing separate, preserve existing public function names and their observable behavior, add type hints and docstrings, and update imports. Avoid unnecessary abstractions.
```

## Prompt 3 – Test all operation modules
**Suggested mode:** Agent

```text
Complete test_operations.py with pytest tests for valid and invalid payment, refund and transfer operations. Verify the shared validation is consistently applied by every module. Identify remaining duplicated logic. Run tests if possible and report actual results.
```

## Verification instruction
Do not treat generated code as verified. Run the commands in the lab README, inspect the diff and record actual results.