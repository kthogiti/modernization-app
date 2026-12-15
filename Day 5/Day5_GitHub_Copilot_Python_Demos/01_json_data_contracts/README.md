# Project 1 – JSON Parsing, Serialization and Data Contracts

## Objective
Parse JSON strings and files, serialize Python objects, and validate incoming employee data.

## Steps in VS Code
1. Open this folder in VS Code.
2. Open `main.py`.
3. Ask Copilot to explain the four JSON APIs used in the code.
4. Run `python 01_json_data_contracts/main.py` from the package root.
5. Change the JSON string to remove `name` or provide an invalid `salary`.
6. Run again and inspect the validation error.
7. Use the prompts in the root `COPILOT_PROMPTS.md` to extend the model.

## Expected learning
- `loads` / `dumps` operate on strings.
- `load` / `dump` operate on file objects.
- `TypedDict` documents expected shape for static type checkers.
- Pydantic validates data at runtime.
