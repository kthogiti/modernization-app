---
name: comparative-banking-lab
description: Plan and implement a multi-file transaction decision engine.
---

Read TODO.md and repository instructions.

First provide a plan only: impacted files, module boundaries, interfaces,
assumptions, acceptance criteria and test plan. Do not code yet.

After review, implement model, validator, risk engine, approval engine, audit
repository, transaction service, main.py and pytest tests. Use Decimal, dataclasses,
type hints and docstrings. Centralise thresholds. Only APPROVED can be PROCESSED.

Then verify boundary cases, invalid inputs, audit creation and processing outcomes.
Report actual test results; do not claim tests passed unless executed.
