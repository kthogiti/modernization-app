# Project 4 – Asynchronous and Concurrent Programming

## Business scenario
An application looks up employee records from a remote service. Each lookup spends time waiting for I/O. The application should overlap waiting periods while limiting the number of in-flight requests.

## Step-by-step in VS Code
1. Open `main.py` and inspect the TODOs.
2. Execute Prompt 1 to create an async lookup coroutine.
3. Execute Prompt 2 to add a semaphore, timeout and concurrent task orchestration.
4. Run: `python 04_asyncio_concurrency/main.py`.
5. Observe start/completion messages and elapsed time.
6. Change `MAX_CONCURRENT_REQUESTS` from 3 to 5 and compare.
7. Change the simulated failing employee ID and rerun.
8. Ask Copilot to explain why `asyncio.gather(return_exceptions=True)` is used.

## Acceptance criteria
- Uses `async def` and `await`.
- Uses asyncio.sleep only to simulate I/O wait.
- Uses Semaphore to limit concurrency.
- Uses a per-request timeout.
- One task failure does not discard successful results.
- Reports successful and failed requests separately.
