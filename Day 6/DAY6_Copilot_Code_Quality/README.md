# Day 6 – GitHub Copilot for Developers
## Advanced Code Quality, Debugging & Legacy Modernisation

**Environment:** Python 3.12, VS Code, GitHub Copilot Chat, pytest  
**Suggested duration:** 4 hours  
**Labs:** 7 independent hands-on projects

## Learning objectives
By completing these labs, learners will be able to:
- Debug Python applications using Copilot alongside tracebacks, breakpoints and tests.
- Explain unfamiliar and legacy code and document its behavior.
- Refactor code while preserving externally observable behavior.
- Profile and benchmark code before optimizing it.
- Remove duplicated logic using DRY principles.
- Improve readability, maintainability and PEP 8 compliance.
- Modernize a small Flask application with regression tests.

## Important learning design
Each project begins with a deliberately imperfect starter implementation. Learners should first execute and inspect it, then use the supplied prompts in Copilot. **Do not distribute or write the prompt-generated solution before the prompt is executed.** The prompts are the mechanism through which learners generate the implementation during the exercise.

The starter files are complete, runnable exercise inputs—not pre-solved answer keys. Some contain intentional defects or TODOs.

## Prerequisites
- Python 3.12 installed and available on PATH.
- VS Code with the Python and Python Debugger extensions.
- GitHub Copilot and Copilot Chat enabled.
- Familiarity with Python functions, dictionaries, modules and exceptions.

## Initial setup
Open this folder in VS Code. In a terminal:

```bash
python --version
python -m venv .venv
.venv\Scripts\activate
python -m pip install --upgrade pip
```

On macOS/Linux, activate with:

```bash
source .venv/bin/activate
```

Install dependencies separately for each lab using its `requirements.txt`, where provided. Labs are independent.

## Copilot modes
- **Ask:** investigate, explain, compare and plan. Do not modify files.
- **Edit:** implement a focused change in selected files.
- **Agent:** coordinate multi-file changes, tests and documentation. Review every diff.

The exact labels and capabilities can vary by Copilot version and VS Code configuration. If a mode is unavailable, use the closest available chat/edit workflow.

## Recommended workflow for every lab
1. Read that lab's README.
2. Inspect the starter files before prompting.
3. Run the baseline application or tests.
4. Use the prompts in `prompts/copilot-prompts.md` in order.
5. Review every proposed change and ask Copilot to explain anything unclear.
6. Run tests and/or benchmarks yourself.
7. Record the results in the lab's evidence section.

## Safety and quality rules
- Never accept a code change without reviewing it.
- Do not paste secrets, credentials, customer data or confidential source code into Copilot.
- Treat generated explanations as hypotheses; verify them against execution and tests.
- For refactoring, capture baseline behavior first and preserve it unless a requirement explicitly changes.
- For performance work, profile first and benchmark under comparable conditions.
- For dependency upgrades, check official release notes and compatibility information.
- Do not use Flask's development server or debug mode as a production deployment.

## Lab index
| Folder | Topic | 
|---|---|---:|
| `01_debugging_with_copilot` | Debugging and verification | 
| `02_legacy_code_comprehension` | Explain code and legacy analysis | 
| `03_refactoring_with_copilot` | Refactoring techniques | 
| `04_performance_optimisation` | Profiling and optimization | 
| `05_dry_enforcement` | Duplicate code removal and DRY | 
| `06_readability_maintainability` | Readability and maintainability | 
| `07_legacy_modernisation` | Legacy Flask modernization |
