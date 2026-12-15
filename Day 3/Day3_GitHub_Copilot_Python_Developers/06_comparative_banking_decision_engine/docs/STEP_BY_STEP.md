# Demo 06 — Comparative Lab: Intelligent Banking Transaction Decision Engine

## Goal
Compare zero-shot, few-shot, structured, context-aware and refined prompting
strategies against the same business requirements and test suite.

## Setup

1. Open this folder in VS Code.
2. Create/activate a virtual environment.
3. Install dependencies:
   ```bash
   python -m pip install -r requirements.txt
   ```
4. Read `BUSINESS_REQUIREMENTS.md` and the repository custom instructions.

## Recommended lab procedure

### Experiment A — Zero-shot
1. Start with a clean copy or Git branch.
2. Submit Experiment A from `prompts/COPILOT_PROMPTS.md`.
3. Record files generated, missing rules and assumptions.
4. Run the common tests after adapting imports if needed.

### Experiment B — Few-shot
1. Reset to a clean copy or branch.
2. Submit Experiment B.
3. Check whether all examples are matched.
4. Add boundary tests; examples do not define every boundary.

### Experiment C — Structured prompting
1. Reset to a clean copy or branch.
2. Submit Experiment C.
3. Review plan, interfaces and dependencies before code generation.
4. Implement one module at a time.

### Experiment D — Context-aware multi-file
1. Open the project root.
2. Add relevant files through the Copilot Chat context picker or supported file
   references: model, validator, risk engine, approval engine, audit repository,
   transaction service and custom instructions.
3. Submit Experiment D.
4. Review the list of impacted files before accepting changes.

### Experiment E — Iterative refinement
1. Run the tests and capture failures.
2. Submit Experiment E with relevant failure output.
3. Review every proposed change.
4. Run the full test suite again.

## Run reference implementation

```bash
python main.py
python -m pytest -q
```

Expected high-level decisions:
- TXN001: LOW / APPROVED / PROCESSED
- TXN002: HIGH / PENDING_APPROVAL / NOT_PROCESSED
- TXN003: CRITICAL / ENHANCED_REVIEW / NOT_PROCESSED
- TXN004: HIGH / PENDING_APPROVAL / NOT_PROCESSED

## Comparative scorecard

For each strategy record:
- Number of tests passed/failed
- Number of defects found during review
- Missing/incorrect business rules
- Time to reach passing tests
- Maintainability and architecture score (1–5)
- Prompt clarity score (1–5)

Do not compare different model versions or context sizes without recording them.
Do not claim a strategy is objectively best based only on subjective impressions.
