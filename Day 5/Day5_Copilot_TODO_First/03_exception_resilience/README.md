# Project 3 – Exception Handling and Resilience Patterns

## Business scenario
A service integration sometimes fails temporarily because of a network interruption. Invalid business input, however, is a permanent failure and should not be retried.

## Step-by-step in VS Code
1. Read the TODOs in `main.py`.
2. Execute Prompt 1 to add custom exceptions and validation.
3. Execute Prompt 2 to generate a bounded retry function with exponential backoff and jitter.
4. Execute Prompt 3 to add logging and a deterministic simulated service.
5. Run: `python 03_exception_resilience/main.py`.
6. Increase simulated failures beyond the maximum attempts and rerun.
7. Use an invalid amount and verify it is not retried.
8. Run tests after Copilot has generated them: `python -m pytest 03_exception_resilience -v`.

## Acceptance criteria
- Custom business exception for invalid amount.
- Retry only ConnectionError and TimeoutError.
- Bounded maximum attempts.
- Exponential backoff with jitter.
- Permanent ValueError is not retried.
- Logs include attempts and final failure.
- Tests avoid long real sleeps.
