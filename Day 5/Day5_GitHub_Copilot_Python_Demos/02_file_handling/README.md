# Project 2 – File Handling and I/O

## Objective
Discover JSON files, read them safely, transform employee records and create consolidated output.

## Steps in VS Code
1. Inspect the sample files in `input/`.
2. Run `python 02_file_handling/main.py` from the package root.
3. Open `output/employees_consolidated.json` and `output/file_errors.json`.
4. Add a malformed JSON file to `input/` and run again.
5. Delete or rename the input directory to observe directory-level error handling.
6. Ask Copilot to add CSV support as an extension.

## Concepts
- pathlib for portable paths.
- `with open(...)` for automatic resource cleanup.
- UTF-8 encoding.
- Per-file exception handling so one malformed file does not stop other files.
