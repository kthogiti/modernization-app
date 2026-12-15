# Copilot prompts – Project 1

## Prompt 1 – JSON parsing and serialization
> Implement TODOs 3, 5 and 6 in `main.py`. Parse the provided JSON string using `json.loads`, serialize a Python dictionary using `json.dumps` with indentation, then write and read a JSON file using `json.dump` and `json.load`. Use UTF-8 encoding and context managers. Do not implement the Pydantic model yet. Explain the difference between the four methods.

## Prompt 2 – Data contract
> Implement TODOs 1, 2, 4 and 7 in `main.py`. Define EmployeeShape as a TypedDict with employee_id, name, department, salary and active. Define a Pydantic v2 Employee model with employee_id greater than zero, name length at least two, department as a non-empty string, salary greater than zero, and active defaulting to True. Validate the parsed input at runtime. Demonstrate an invalid negative salary and catch ValidationError. Preserve the other code and explain which checks are runtime checks.

## Prompt 3 – Review
> Review the completed Project 1 code. Check JSON parsing, serialization, model validation, type hints, file cleanup and error messages. Identify issues first, then propose the smallest safe corrections. Do not weaken validation.
