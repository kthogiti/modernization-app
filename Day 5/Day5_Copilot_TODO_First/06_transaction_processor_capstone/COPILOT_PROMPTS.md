# Copilot prompts – Project 6 Capstone

Run these prompts in order. Open the named file before submitting the prompt. Ask Copilot to explain the generated implementation and review the diff before accepting.

## Prompt 1 – Data contract (`models.py`)
> Implement TODO 1 in `models.py`. Create a Pydantic v2 Transaction model with transaction_id, account_id, amount, currency and status. Require non-empty identifiers, amount greater than zero, currency exactly three alphabetic letters, and status one of COMPLETED, PENDING or FAILED. Normalize currency and status to uppercase. Add type hints and clear validation messages.

## Prompt 2 – File ingestion (`file_reader.py`)
> Implement TODO 2 in `file_reader.py`. Use pathlib to discover JSON files in sorted order. Read UTF-8 JSON with context managers. Require a top-level list and validate each dictionary with Transaction.model_validate. Collect valid transactions and rejected records containing source filename, transaction ID and validation reason. Handle malformed files and individual invalid records without losing valid records from other files.

## Prompt 3 – Async retry (`retry.py`)
> Implement TODO 3 in `retry.py`. Implement bounded asynchronous retries for ConnectionError and TimeoutError only. Use exponential backoff plus randomized jitter with asyncio.sleep. Re-raise the final exception after max_attempts. Do not retry validation errors or other permanent failures.

## Prompt 4 – Concurrent processor (`processor.py`)
> Implement TODOs 4A–4E in `processor.py`. Simulate an idempotent async downstream operation with one deterministic transient failure that succeeds on retry. Limit concurrency with asyncio.Semaphore. Use asyncio.gather(return_exceptions=True) to isolate per-transaction failures. Return successful records and failure reasons. Write the report safely through a temporary file, flush and fsync it, then replace the destination. Include total_records, successful_records, rejected_records, transactions, rejected and processing_duration_seconds. Keep output order deterministic.

## Prompt 5 – Application integration (`main.py`)
> Implement TODOs 5A and 5B in `main.py`. Configure logging to console and logs/transaction_processor.log. Load valid and rejected records from input, run the async pipeline, and print the report summary. Use project-relative paths and do not hard-code machine-specific paths.

## Prompt 6 – Duplicate detection extension
> Extend the ingestion pipeline to detect duplicate transaction IDs across all input files. Keep the first occurrence and reject subsequent occurrences with source filename, transaction ID and a clear duplicate reason. Add tests for duplicates appearing in different files. Preserve all existing validation behavior.

## Prompt 7 – Testing
> Generate pytest tests for the capstone: valid and invalid Pydantic records, malformed JSON file handling, invalid individual records, retry success, retry exhaustion, non-retry of validation errors, concurrency limit, isolated task failure, and atomic report output. Use temporary directories and deterministic mocks. Avoid real network calls and long sleeps.

## Prompt 8 – Final code review
> Review the completed capstone for data loss, duplicate processing, unsafe retry behavior, unhandled exceptions, resource cleanup, concurrency limits, deterministic output, sensitive data in logs and test coverage. Report findings by severity first. Do not make changes until I approve the proposed fixes.
