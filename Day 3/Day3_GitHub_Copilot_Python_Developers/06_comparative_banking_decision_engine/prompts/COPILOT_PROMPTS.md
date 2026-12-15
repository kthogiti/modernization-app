# Copilot Prompts — Comparative Banking Decision Engine

## Experiment A — Zero-shot

Build a Python banking transaction decision engine. It should validate
transactions, classify risk, determine approval, process eligible transactions
and maintain audit records. Use clean Python, type hints and pytest tests.

Record the generated file structure, defects and test results.

## Experiment B — Few-shot

Implement the decision engine and follow these examples:
- INR 5,000 DOMESTIC → LOW → APPROVED
- INR 75,000 DOMESTIC → MEDIUM → APPROVED
- INR 250,000 DOMESTIC → HIGH → PENDING_APPROVAL
- INR 750,000 DOMESTIC → CRITICAL → ENHANCED_REVIEW
- INR 150,000 INTERNATIONAL → HIGH → PENDING_APPROVAL
- INR 600,000 INTERNATIONAL → CRITICAL → ENHANCED_REVIEW

Use the complete business rules in `docs/BUSINESS_REQUIREMENTS.md`, not examples
alone. Include tests.

## Experiment C — Structured decomposition

Act as a senior Python architect. Analyse the requirements in
`docs/BUSINESS_REQUIREMENTS.md`. Do not code yet. Identify modules, dependencies,
interfaces, assumptions, acceptance criteria and an implementation sequence.
Then implement one module at a time and test each module.

## Experiment D — Context-aware multi-file change

Attach the relevant model, validation, risk, approval, audit and service files,
plus `.github/copilot-instructions.md`. Implement the INTERNATIONAL rules across
all impacted modules. First list impacted files and explain the changes. Preserve
existing behaviour, avoid duplicated rules, update tests and run the full suite.

## Experiment E — Refinement and review

Review all modified files. Check business-rule accuracy, threshold boundaries,
imports, function signatures, audit creation, rejection paths and test coverage.
Fix only confirmed defects. Run the complete test suite and report exact results.

## Comparative protocol

Run each strategy in a clean copy or Git branch so earlier generated code does
not contaminate later experiments. Use the same acceptance tests for all
strategies. Record elapsed time, failing tests, defects and rubric scores.
