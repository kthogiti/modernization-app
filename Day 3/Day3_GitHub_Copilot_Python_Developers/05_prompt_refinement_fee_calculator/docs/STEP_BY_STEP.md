# Demo 05 — Prompt Refinement and Iteration Loop

## Goal
Demonstrate how an initial vague prompt can be progressively improved with
business rules, constraints, edge cases and test feedback.

## Steps

1. Open the folder in VS Code.
2. Open `fee_calculator.py`.
3. Submit Iteration 1 from the prompt file. Discuss the assumptions.
4. Submit Iteration 2 and compare the generated code.
5. Submit Iteration 3 and inspect how validation and Decimal handling change.
6. Run:
   ```bash
   python main.py
   python -m pytest -q
   ```
7. If a test fails, paste the relevant traceback and ask Copilot to diagnose it.
8. Submit Iteration 4. Review the diff before accepting changes.
9. Record each prompt revision and the quality improvement observed.

## Expected sample output
```
50.00
500.00
```

## Learning point
Prompt refinement should be evidence-led: use acceptance criteria, failing tests,
and explicit constraints rather than repeatedly asking Copilot to "make it better".
