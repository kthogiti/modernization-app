# Lab 1 – Copilot Prompts

**Important:** The implementation is intentionally not included in this package. Run these prompts in VS Code so Copilot generates the requested code or documentation during the exercise.

## Prompt 1 – Root-cause analysis
**Copilot mode:** Ask

```text
Analyze transaction_service.py and main.py. Identify logical defects, runtime errors, missing validations and boundary-condition defects. Do not modify any files. For each finding explain the root cause, triggering input, expected versus actual behavior, business impact and proposed fix. Distinguish confirmed defects from assumptions.
```

## Prompt 2 – Generate corrected transaction service
**Copilot mode:** Edit

```text
Modify transaction_service.py to fix the confirmed defects. Validate required transaction fields, reject non-numeric, zero and negative amounts, validate customer_type against REGULAR and PREMIUM, and apply the fee slabs consistently. Use meaningful exceptions, type hints and docstrings. Preserve function names and result dictionary keys. Do not change unrelated files. If a business rule is ambiguous, ask for clarification or document the assumption rather than inventing a rule.
```

## Prompt 3 – Generate pytest tests
**Copilot mode:** Edit

```text
Generate pytest tests in test_transaction_service.py. Cover regular and premium customers, fee slab boundaries, zero and negative amounts, missing fields, invalid customer types and non-numeric amounts. Use parametrization where appropriate. Assert expected values and exception types. Do not weaken tests just to make the implementation pass.
```
