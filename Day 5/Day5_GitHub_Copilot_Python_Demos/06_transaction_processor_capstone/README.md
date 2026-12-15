# Project 6 – Robust Transaction Processing Capstone

## Business scenario
An operations team receives JSON transaction files from multiple upstream systems. The application must validate the records, reject invalid transactions with reasons, simulate a transient downstream failure, process independent records concurrently, and produce a consolidated report.

This is a classroom simulation only. It does not connect to a bank, payment network or external API.

## Project structure

- `input/`: sample transaction JSON files
- `output/`: generated consolidated report
- `logs/`: application log
- `models.py`: Pydantic data contract
- `file_reader.py`: JSON file reader
- `retry.py`: transient failure retry helper
- `processor.py`: async processing and report creation
- `main.py`: application entry point
- `tests/`: automated tests

## Step-by-step execution in VS Code

1. Open the package root in VS Code.
2. Inspect all files in `input/`.
3. Read `models.py` and discuss required fields and validation rules.
4. Read `file_reader.py` and identify the malformed-file and malformed-record paths.
5. Read `retry.py` and discuss why only transient exceptions are retried.
6. Read `processor.py` and identify the semaphore and per-record failure isolation.
7. Run from the package root:
   ```bash
   python 06_transaction_processor_capstone/main.py
   ```
8. Open `06_transaction_processor_capstone/output/transaction_report.json`.
9. Inspect `logs/transaction_processor.log`.
10. Run tests:
    ```bash
    python -m pytest 06_transaction_processor_capstone/tests -v
    ```
11. Add a duplicate transaction ID to a sample file and use the Copilot prompt to implement duplicate detection as an extension.

## Expected result
The supplied sample data has four transaction records: three should pass validation and one has a negative amount and should be rejected. A simulated transient downstream error is retried before successful processing.

## Design notes
- Pydantic validates untrusted records at runtime.
- Invalid records are rejected individually; other records continue.
- The demo retry wraps a simulated downstream operation and is intentionally idempotent.
- `asyncio.Semaphore` bounds concurrent work.
- `asyncio.gather` with `return_exceptions=True` isolates task failures.
- Output is written to a temporary file and replaced into place after serialization.
- Production financial processing would require durable state, idempotency keys, audit controls, authorization, encryption and operational monitoring.
