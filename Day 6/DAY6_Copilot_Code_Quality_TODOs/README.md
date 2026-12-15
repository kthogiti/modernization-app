# Day 6 – GitHub Copilot for Developers
## Prompt-First Edition: Debugging, Refactoring and Legacy Modernisation

**Python:** 3.12  
**IDE:** Visual Studio Code  
**Assistant:** GitHub Copilot Chat  
**Labs:** 7

## Important delivery rule
This is a **prompt-first learner package**.

- The package contains starter code, intentionally imperfect legacy code, TODO markers, test scaffolds and Copilot prompts.
- It does **not** contain the code that Copilot is expected to generate in response to the prompts.
- Learners must execute the prompts in VS Code. Copilot should create or modify the implementation during the exercise.
- Do not pre-fill TODO sections with the expected solution.
- Do not distribute a completed/solved version before the lab.

Where an exercise requires existing code to debug, explain or refactor, the starter includes only the legacy or deliberately imperfect source needed for that task. This is input to the exercise, not a Copilot-generated answer.

## Learning objectives
1. Debug Python applications using Copilot, breakpoints, tracebacks and tests.
2. Explain unfamiliar code and document legacy behavior.
3. Refactor code while preserving business behavior.
4. Profile and optimize performance using measured evidence.
5. Remove duplicated logic using DRY principles.
6. Improve readability, maintainability and PEP 8 compliance.
7. Modernize a legacy Flask application with regression tests.

## Setup
Open the root folder in VS Code. Use a terminal:

```bash
python --version
python -m venv .venv
.venv\Scripts\activate
python -m pip install --upgrade pip
```

For macOS/Linux:

```bash
source .venv/bin/activate
```

Install dependencies from the relevant lab's `requirements.txt`.

## Copilot workflow
- **Ask:** investigate, explain, identify defects and plan. No source modification should be requested.
- **Edit:** generate or modify code for a focused task.
- **Agent:** generate or coordinate multiple files, tests and documentation.

Mode names and availability may differ by Copilot/VS Code version. Review all changes before accepting them.

## Required workflow in every lab
1. Read the lab README.
2. Inspect the starter files and TODOs.
3. Run the baseline code where applicable.
4. Execute Prompt 1 in the specified Copilot mode.
5. Review Copilot's response; do not assume it is correct.
6. Execute the next prompt to generate the required code.
7. Inspect the generated files and diffs.
8. Run tests, application commands or benchmarks.
9. Record actual results in `LEARNER_EVIDENCE.md`.

## Security and quality
- Do not paste secrets, credentials, customer information or confidential code into Copilot.
- Verify generated code through execution, tests and code review.
- For refactoring, preserve existing behavior unless a change is explicitly requested.
- For performance, profile and benchmark before making claims.
- Verify dependency versions against official release notes and compatibility documentation.
- Do not use Flask development server/debug mode in production.

## Project map
| Lab | Topic | 
|---|---|---:|
| 01 | Debugging with Copilot | 
| 02 | Explain Code & Legacy Comprehension | 
| 03 | Refactoring Techniques | 
| 04 | Performance Optimisation | 
| 05 | Duplicate Code Removal & DRY | 
| 06 | Readability & Maintainability | 
| 07 | Legacy Modernisation | 
