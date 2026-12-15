# Project 2 – File Handling and I/O Operations

## Business scenario
An organization receives employee JSON files in a daily drop folder. The application consolidates valid employee records and records file-level failures.

## Step-by-step in VS Code
1. Inspect the two sample files in `input/`.
2. Open `main.py` and locate TODOs.
3. Execute Prompt 1, review the implementation, and accept it only after checking the file paths and exception handling.
4. Execute Prompt 2 to add the output and error report.
5. Run: `python 02_file_handling/main.py`.
6. Inspect `output/employees_consolidated.json`, `output/file_errors.json` and the log.
7. Add `input/bad.json` containing malformed JSON and run again.
8. Confirm valid files are still processed and the malformed file is recorded.

## Acceptance criteria
- Use pathlib and a configurable project-relative input/output directory.
- Discover `.json` files deterministically.
- Use UTF-8 and context managers.
- Validate the top-level JSON structure.
- Continue processing other files after an individual file error.
- Generate consolidated output and an error report.
