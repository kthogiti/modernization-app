# Copilot Prompts — Task Decomposition

## Prompt A — Architecture and task breakdown (do not code yet)

Act as a senior Python engineer. Design a small banking transaction evaluation
application with a transaction model, validation, risk classification and
approval decision. Do not generate code yet. List functional modules, tasks,
dependencies, file names, public interfaces, assumptions and acceptance criteria.
Propose an implementation sequence.

## Prompt B — Implement one task at a time

Implement only the transaction data model in `models.py` using a dataclass and
Decimal for money. Include type annotations and a docstring. Do not implement
validation, risk or approval logic in this file.

## Prompt C — Implement validation

Using the existing `models.py`, implement input validation in `validator.py`.
Do not duplicate the model. Reject missing identifiers, identical accounts,
non-positive/non-finite amounts and unsupported currencies.

## Prompt D — Implement risk and approval separately

Implement `risk_engine.py` and `approval_engine.py` as separate modules with
small public functions. Keep risk classification independent of approval
decisions. Add tests for boundaries and invalid categories.

## Prompt E — Integration review

Inspect all project files. Verify import paths, function signatures, business
rules and tests. Identify inconsistencies before changing code. Then propose
minimal fixes and run the tests.
