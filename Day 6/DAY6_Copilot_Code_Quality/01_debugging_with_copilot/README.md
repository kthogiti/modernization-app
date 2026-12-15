# Lab 1 – Debugging with GitHub Copilot
**Suggested time:** 30 minutes

## Scenario
A financial operations service calculates transaction fees. The starter implementation contains logical defects and lacks input validation.

## Files
- `transaction_service.py`: deliberately imperfect service.
- `main.py`: sample execution.
- `test_transaction_service.py`: test TODOs.
- `prompts/copilot-prompts.md`: prompts to run in sequence.

## Step-by-step
1. Open this folder in VS Code.
2. Create and activate a virtual environment if you have not already done so.
3. Run `python main.py` and inspect the output.
4. Open `transaction_service.py`; set a breakpoint inside `calculate_fee`.
5. Press F5, select the Python debugger if prompted, and inspect `amount`, `customer_type` and `fee`.
6. Run Prompt 1 in Copilot Ask mode. Do not edit code yet.
7. Compare the analysis with the observed runtime behavior.
8. Run Prompt 2 in Edit mode and review the diff.
9. Complete the tests using Prompt 3.
10. Run `python -m pytest -v`.

## Learner TODOs
- Identify at least three defects or missing validations.
- Inspect one execution using a breakpoint.
- Explain the fee boundary conditions.
- Generate and run tests for normal, boundary and invalid inputs.
- Record which defects were found by runtime inspection versus Copilot.

## Evidence
Save terminal output, test results and a short defect/fix table in your submission.
