# Demo 01 — Zero-shot Prompting: Transaction Validator

## Goal
Generate a transaction validation function from a requirement without supplying
worked input/output examples.

## Steps in VS Code

1. Open this folder as the VS Code workspace.
2. Create and activate `.venv` using `COMMON_SETUP.md`.
3. Install dependencies with `python -m pip install -r requirements.txt`.
4. Open `transaction_validator.py`.
5. Open Copilot Chat and submit Prompt A from `prompts/COPILOT_PROMPTS.md`.
6. Ask Copilot to propose code in the open file. Review the proposal before accepting.
7. Compare the generated implementation with the reference implementation.
8. Run:
   ```bash
   python main.py
   python -m pytest -q
   ```
9. Submit Prompt B and observe how explicit boundary conditions improve the result.
10. Record any defects found and the prompt change that fixed each defect.

## Expected sample result
For amount 650000 and currency INR, the status is `PENDING_APPROVAL` and
`approval_required` is `True`.

## Discussion
- What did Copilot infer without examples?
- Which assumptions were incorrect or incomplete?
- Did adding boundary conditions improve correctness?
