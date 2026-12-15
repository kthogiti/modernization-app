# Demo 03 – Context Awareness Comparison

## Goal
Generate the same method with limited context and with explicit model, repository and test context. Compare the outputs.

## Step-by-step
1. Open this folder in VS Code.
2. Open `services/employee_service.py` only.
3. In Copilot Chat, ask Prompt A from `COPILOT_PROMPTS.md`. Save the response in your notes; do not overwrite the target yet.
4. Next, attach `models/employee.py`, `repositories/employee_repository.py` and `tests/test_employee_service.py` to Copilot Chat using the file context picker or `#file` references.
5. Ask Prompt B.
6. Implement the better version in `services/employee_service.py`.
7. Run `python -m pytest -q` from this folder.
8. Use VS Code Source Control diff or compare your saved outputs.

## Important
Opening files is not a guarantee that every file is included in model context. Explicitly attach relevant files and inspect the context indicators in Copilot Chat. Results can vary by model, extension version and context availability.
