# Day 3 — GitHub Copilot for Python Developers
## Scaffold-first practical pack

**This package intentionally contains no completed solution implementations.**
Learners generate the application code by invoking prompts in GitHub Copilot Chat.
Starter `.py` files contain TODO markers only.

## Projects
1. `01_zero_shot_validator` — Zero-shot transaction validation
2. `02_few_shot_risk_classifier` — Few-shot risk classification
3. `03_task_decomposition` — Modular transaction app, generated task-by-task
4. `04_context_custom_instructions` — Repository and path-specific instructions
5. `05_prompt_refinement` — Transaction fee calculator and iteration
6. `06_comparative_lab` — Multi-file banking decision engine
7. `07_assignment_leave_management` — Independent assignment
8. `08_assignment_ecommerce` — Independent assignment

## Prerequisites
- VS Code
- Python 3.10+ (3.12 recommended)
- Microsoft Python extension
- GitHub Copilot and Copilot Chat enabled for your account/organization

## Setup
Open one project folder at a time in VS Code.

Windows PowerShell:
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS/Linux:
```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

At the beginning, code is intentionally incomplete. Invoke the relevant prompt,
review the generated diff, accept appropriate changes, then run:
```bash
python main.py
python -m pytest -q
```

## How prompts work
Files in `.github/prompts/*.prompt.md` are reusable prompt templates; they do not
execute merely because a project is opened. Invoke them from Copilot Chat using
the prompt picker or supported `/prompt-name` workflow. If that is unavailable,
open the prompt file, copy its body and submit it in Copilot Chat.

`.github/copilot-instructions.md` supplies reusable coding guidance in supported
workspace chat workflows. It is not an executable task.

## Important
- No completed generated code is provided at the start.
- Copilot output must be reviewed and tested.
- Banking rules are fictional classroom rules, not actual financial policy.
- Never paste confidential customer data, credentials or secrets into Copilot
  unless organizational policy explicitly permits it.
