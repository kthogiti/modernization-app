# Copilot prompts – Project 3

## Prompt 1 – Custom exceptions and validation
> Implement TODO 1 and TODO 3 in `main.py`. Define InvalidAmountError as a ValueError subclass and RetryExhaustedError as a RuntimeError subclass. Implement validate_amount so zero and negative values raise InvalidAmountError. Add type hints and docstrings.

## Prompt 2 – Retry and backoff
> Implement TODO 4. Retry only ConnectionError and TimeoutError. Do not retry ValueError or other permanent failures. Enforce max_attempts. Use exponential backoff with a small random jitter. Use the injected sleep and random_value callables so unit tests can avoid real waiting. Raise RetryExhaustedError after the final transient failure and preserve the original exception as the cause.

## Prompt 3 – Logging and simulation
> Implement TODOs 2, 5 and 6. Configure useful logging, create a deterministic service simulation that fails a configured number of times and then succeeds, and demonstrate successful retry. Also show the exhausted retry case in a controlled way. Do not log secrets or sensitive payloads.

## Prompt 4 – Tests
> Create pytest tests for eventual success, retry exhaustion, non-retry of ValueError and invalid amount. Inject a fake sleep function and deterministic random source. Assert the exact number of attempts. Do not use real multi-second sleeps.
