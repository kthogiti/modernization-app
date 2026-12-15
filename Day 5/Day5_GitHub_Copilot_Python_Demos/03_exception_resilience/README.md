# Project 3 – Exception Handling and Resilience

## Objective
Use custom exceptions, structured logging and a bounded retry policy for transient failures.

## Steps in VS Code
1. Open `main.py` and review the custom exception and retry function.
2. Run `python 03_exception_resilience/main.py` from the package root.
3. Observe that the simulated service fails twice and then succeeds.
4. Change `failures_before_success` to a value greater than `max_attempts`.
5. Run again and observe the final controlled failure.
6. Set a negative amount to see that validation failure is not retried.
7. Review `application.log`.

## Important
The demo retries only ConnectionError and TimeoutError. It uses exponential backoff plus jitter. The sleep function is injectable so tests can avoid waiting.
