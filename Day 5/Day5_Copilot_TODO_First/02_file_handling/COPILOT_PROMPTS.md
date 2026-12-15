# Copilot prompts – Project 2

## Prompt 1 – File reader
> Implement TODOs 1 and 2 in `main.py`. Use pathlib, UTF-8 encoding and context managers. The JSON file must contain a list of dictionaries. Raise a clear ValueError for a wrong top-level structure or non-object record. Configure logging to both console and `output/file_processing.log`. Explain why `with open` is preferred.

## Prompt 2 – Batch processing and output
> Implement TODOs 3, 4 and 5. Discover all JSON files in the input directory in sorted order. Process each file independently so malformed JSON, permission problems or invalid structures are recorded and do not prevent other files from being processed. Extract employee_id, name and department and include source_file. Write consolidated records and errors to separate JSON files. Add useful log messages. Do not silently discard errors.

## Prompt 3 – Review and extension
> Review this file processor for path portability, resource cleanup, malformed input, exception scope and logging. Then extend it to report the number of records processed per file. Add a test strategy using pytest tmp_path; do not hard-code absolute paths.
