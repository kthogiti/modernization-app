# Lab 1 – GitHub Copilot Prompts

Run prompts in sequence. Use Ask for analysis, Edit for focused implementation and Agent for coordinated multi-file work. Review generated changes before accepting them.

## Prompt 1 – Root-cause analysis
**Suggested mode:** Ask

```text
Analyze transaction_service.py and main.py. Identify potential logical defects, runtime errors, missing validations and boundary-condition defects. Do not modify code. For each finding, explain the root cause, triggering input, expected versus actual behavior, business impact and a proposed fix. Distinguish confirmed defects from assumptions.
```

## Prompt 2 – Fix defects with minimal changes
**Suggested mode:** Edit

```text
Fix the confirmed defects in transaction_service.py. Validate required transaction fields, reject non-numeric, zero and negative amounts, validate customer_type against the supported values REGULAR and PREMIUM, and apply the fee slabs consistently. Use meaningful exceptions, type hints and docstrings. Preserve the existing function names and result dictionary keys. Do not change unrelated files. Explain any business-rule ambiguity rather than inventing a rule.
```

## Prompt 3 – Generate pytest coverage
**Suggested mode:** Edit

```text
Complete test_transaction_service.py with pytest tests for regular and premium customers, fee slab boundaries, zero and negative amounts, missing fields, invalid customer types and non-numeric amounts. Use parametrization where appropriate. Assert exact expected values and exception types. Do not weaken tests to make implementation pass.
```

## Verification instruction
Do not treat generated code as verified. Run the commands in the lab README, inspect the diff and record actual results.