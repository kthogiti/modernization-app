# Lab 6 – Readability and Maintainability Improvement
**Suggested time:** 25 minutes

## Scenario
The customer classification function works for its sample inputs but uses unclear names, magic numbers, a comparison to True and no documentation.

## Step-by-step
1. Run `python main.py` to capture sample behavior.
2. Run Prompt 1 in Ask mode.
3. Discuss naming, constants, Boolean expressions, type hints and PEP 8.
4. Run Prompt 2 in Edit mode.
5. Run Prompt 3 to generate tests and quality-tool guidance.
6. Install Ruff: `python -m pip install ruff`.
7. Run `ruff check .` and `ruff format --check .`.
8. Run `python -m pytest -v` after tests are generated.

## Learner TODOs
- Explain what each original parameter represents.
- Identify all magic numbers.
- Preserve the existing classification behavior unless a change is explicitly agreed.
- Record Ruff findings before and after formatting.
