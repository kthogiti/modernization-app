# Demo 02 — Few-shot Prompting: Risk Classifier

## Goal
Show Copilot examples of expected input/output behaviour, then ask it to infer
the classification implementation.

## Steps

1. Open this folder in VS Code.
2. Create/activate `.venv` and install `requirements.txt`.
3. Open `risk_classifier.py`.
4. Submit Prompt A from `prompts/COPILOT_PROMPTS.md` in Copilot Chat.
5. Ask Copilot to implement the function and tests.
6. Compare its thresholds with the examples. Ask it to state any inferred boundary.
7. Submit Prompt B to make all boundaries explicit.
8. Run:
   ```bash
   python main.py
   python -m pytest -q
   ```
9. Discuss why examples alone may leave gaps between sample values.

## Expected output
```
5000 LOW
75000 MEDIUM
250000 HIGH
750000 CRITICAL
```

## Learning point
Few-shot examples communicate a pattern, but critical business boundaries should
still be explicitly stated and tested.
