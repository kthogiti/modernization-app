# Copilot Prompts — Context and Custom Instructions

## Prompt A — Verify repository instructions

Create a small transaction fee service in `fee_service.py` and pytest tests.
Follow the repository's coding standards. Before coding, summarise which
project instructions are relevant to this task.

## Prompt B — Use path-specific instructions

Review the tests under `tests/`. Ensure they follow the path-specific test
instructions. Add tests for invalid transaction types and non-finite amounts.

## Prompt C — Context optimisation

Use only `fee_service.py`, `tests/test_fee_service.py`, and the applicable
instruction files as context. Explain the current public interface and add a
maximum-fee cap of INR 500 without changing unrelated behaviour. First identify
the impacted files, then implement and test.

## Prompt D — Diagnose missing context

Given a code-generation task, list the additional file, business rule or interface
information that would reduce ambiguity. Do not invent missing requirements.
