# Lab 1 – Debugging with Copilot
**Duration:** 30 minutes

## Scenario
A transaction service calculates fees but has logical defects and insufficient validation. This source is deliberately imperfect and is the debugging target—not a completed solution.

## TODOs
1. Run `python main.py`.
2. Inspect the output and identify suspicious results.
3. Set a breakpoint in `calculate_fee` and run with F5.
4. Inspect local variables and step through the function.
5. Execute Prompt 1 (Ask) to request root-cause analysis without edits.
6. Compare the analysis with your debugging observations.
7. Execute Prompt 2 (Edit) to generate the corrected implementation.
8. Execute Prompt 3 (Edit) to generate pytest tests in the test scaffold.
9. Run `python -m pytest -v`.
10. Record defects and actual test results in the root `LEARNER_EVIDENCE.md`.

## Files
- `transaction_service.py`: intentionally defective source to investigate.
- `main.py`: sample driver.
- `test_transaction_service.py`: TODO-only test scaffold.
- `prompts/copilot-prompts.md`: prompts that generate the fixes and tests.
