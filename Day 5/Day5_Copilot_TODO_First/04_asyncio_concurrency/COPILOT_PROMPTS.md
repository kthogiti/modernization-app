# Copilot prompts – Project 4

## Prompt 1 – Coroutine
> Implement TODO 1 in `main.py`. Create an async employee lookup that uses the supplied semaphore as an async context manager, simulates a one-second I/O wait with asyncio.sleep, raises ConnectionError for IDs in FAIL_EMPLOYEE_IDS, and otherwise returns an employee dictionary. Explain async, await and semaphore.

## Prompt 2 – Concurrent orchestration
> Implement TODOs 2 and 3. Create one awaitable per employee ID, apply asyncio.wait_for with a configurable timeout, and use asyncio.gather(return_exceptions=True). Separate successful records and failures, print counts and elapsed time. Keep the concurrency limit controlled by MAX_CONCURRENT_REQUESTS. Do not use time.sleep inside coroutine code.

## Prompt 3 – Review
> Review the async implementation for un-awaited coroutines, blocking calls inside async functions, semaphore scope, timeout handling and task failure isolation. Suggest the smallest safe improvements and explain them.
