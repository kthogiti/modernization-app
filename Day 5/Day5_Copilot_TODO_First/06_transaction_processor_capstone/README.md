# Project 6 – Robust Transaction Processing Capstone

## Business scenario
An operations team receives JSON transaction files from upstream systems. The application must validate each record, reject invalid records with reasons, simulate a transient downstream failure, process independent valid records concurrently, and produce a consolidated report.

This is a classroom simulation. It does not connect to a bank, payment network or external API.

## Step-by-step in VS Code
1. Inspect the sample transaction files in `input/`.
2. Open `models.py`; use Prompt 1 to create the Pydantic contract.
3. Open `file_reader.py`; use Prompt 2 to read files and separate invalid records.
4. Open `retry.py`; use Prompt 3 to implement bounded async retry.
5. Open `processor.py`; use Prompt 4 to implement concurrent processing and report output.
6. Open `main.py`; use Prompt 5 to integrate the modules.
7. Run from package root: `python 06_transaction_processor_capstone/main.py`.
8. Inspect `output/transaction_report.json` and `logs/transaction_processor.log`.
9. Run tests after Copilot generates them:
   `python -m pytest 06_transaction_processor_capstone/tests -v`
10. Add duplicate transaction IDs to sample data and use Prompt 6 to implement duplicate detection.

## Expected behavior
The supplied data contains four transaction records. Three should pass validation; one has a negative amount and should be rejected. A simulated transient downstream failure should be retried before success.

## Acceptance criteria
- Pydantic runtime validation.
- File-level and record-level error handling.
- Valid records continue when another record is invalid.
- Only transient errors are retried.
- Async concurrency has a configurable upper bound.
- Individual task failures are isolated.
- Report includes total, successful and rejected counts, records, reasons and duration.
- Report is written via temporary file and replaced after successful serialization.
- Tests cover validation, file reading, processing and report writing.

## Production caveat
Real financial transaction processing requires durable state, idempotency keys, audit controls, authorization, encryption, reconciliation and monitoring. The retry simulation here is not a production payment design.
