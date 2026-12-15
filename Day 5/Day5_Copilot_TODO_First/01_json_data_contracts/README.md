# Project 1 – JSON Parsing, Serialization and Data Contracts

## Business scenario
An employee service receives employee records as JSON. The service must parse the payload, validate its contract, and serialize valid data for downstream systems.

## Learning objectives
- Understand JSON object/array and Python dict/list mapping.
- Use `json.loads`, `json.dumps`, `json.load`, and `json.dump`.
- Understand static shape hints with `TypedDict`.
- Validate untrusted data at runtime with Pydantic.

## Step-by-step in VS Code
1. Open `main.py` and read each TODO.
2. Open `COPILOT_PROMPTS.md`.
3. Run Prompt 1 to implement JSON string parsing and serialization.
4. Review the code and ask Copilot to explain the four JSON APIs.
5. Run Prompt 2 to implement the Pydantic contract and validation.
6. Review the generated model and validation constraints.
7. Execute from the package root: `python 01_json_data_contracts/main.py`.
8. Change the salary to a negative value and run again.
9. Remove the employee name and rerun to observe validation behavior.

## Acceptance criteria
- JSON text is parsed into a Python object.
- A valid employee record is validated at runtime.
- The validated record can be serialized as indented JSON.
- A JSON file can be written and read back.
- Invalid data produces a clear validation error, not a silent success.
