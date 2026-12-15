# GitHub Copilot for Python Developers — Day 3 Practical Pack

This package contains runnable Python demonstrations, student instructions,
Copilot prompts, tests, and assignments for Day 3.

## Contents

| Folder | Demonstration | Main concept |
|---|---|---|
| `01_zero_shot_transaction_validator` | Banking transaction validation | Zero-shot prompting |
| `02_few_shot_risk_classifier` | Transaction risk classification | Few-shot prompting |
| `03_task_decomposition_transaction_app` | Modular transaction workflow | Task decomposition and structured prompting |
| `04_context_and_custom_instructions` | Team coding standards and scoped instructions | Context optimisation |
| `05_prompt_refinement_fee_calculator` | Transaction fee calculator | Prompt refinement and iteration |
| `06_comparative_banking_decision_engine` | Multi-file banking decision engine | Comparative lab, workspace context |
| `07_assignment_employee_leave` | Employee leave management | Independent assignment |
| `08_assignment_ecommerce_orders` | E-commerce order processing | Independent assignment |

## Requirements

- Python 3.10+ (examples are compatible with Python 3.12)
- Visual Studio Code
- GitHub Copilot extension and access to Copilot Chat
- Python extension for VS Code
- `pytest` for automated tests

No API key is required for the Python demos. GitHub Copilot availability depends on
the user's GitHub account and subscription/organization policy.

## Quick start

1. Extract the ZIP.
2. Open one project folder at a time in VS Code.
3. Open the integrated terminal (`Terminal > New Terminal`).
4. Create and activate a virtual environment:

   **Windows PowerShell**
   ```powershell
   python -m venv .venv
   .venv\Scripts\Activate.ps1
   ```

   **macOS/Linux**
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

5. Install project dependencies:
   ```bash
   python -m pip install -r requirements.txt
   ```
6. Follow the project's `docs/STEP_BY_STEP.md`.
7. Use the prompts in `prompts/COPILOT_PROMPTS.md` in Copilot Chat.
8. Run the application and tests as documented.

## Suggested order

Use folders 01–06 in sequence. Folders 07–08 are learner assignments.
For the comparative lab, first let learners generate/refine code with Copilot,
then compare it against the supplied reference implementation and tests.

## Important and safety notes

- Copilot-generated code is a proposal. Review every change before accepting it.
- Never paste real customer data, credentials, account numbers, secrets, or
  confidential source code into an AI assistant unless explicitly permitted by
  organizational policy.
- The banking rules in these examples are fictional training rules, not actual
  banking, legal, AML, sanctions, or regulatory policy.
- The examples are educational prototypes. They do not implement production-grade
  persistence, authentication, authorization, encryption, concurrency control,
  maker-checker controls, or regulatory compliance.
- The reference code is intentionally compact to support learning. Discuss the
  additional controls required before any real-world deployment.

## Troubleshooting

- If `pytest` is not found, activate the virtual environment and run
  `python -m pip install -r requirements.txt`.
- If imports fail, open the individual project root (the folder containing
  `main.py`) as the VS Code workspace.
- If PowerShell blocks activation, use `Set-ExecutionPolicy -Scope Process
  -ExecutionPolicy Bypass` in that terminal, then activate the environment.
- If Copilot does not appear to use an instruction file, check the Copilot Chat
  References/context view and confirm the correct project root is open.
