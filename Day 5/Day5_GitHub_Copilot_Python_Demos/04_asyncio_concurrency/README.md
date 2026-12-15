# Project 4 – Asyncio and Concurrent I/O

## Objective
Simulate multiple employee API lookups concurrently, enforce a concurrency limit, and isolate individual failures.

## Steps in VS Code
1. Open `main.py`.
2. Run `python 04_asyncio_concurrency/main.py` from the package root.
3. Observe the start/completion messages and total duration.
4. Change `MAX_CONCURRENT_REQUESTS` from 3 to 5.
5. Add another employee ID or modify `FAIL_EMPLOYEE_IDS`.
6. Run again and compare the successful and failed result lists.

## Concepts
- `async def` declares a coroutine function.
- `await` yields control while an awaitable is pending.
- `asyncio.gather(..., return_exceptions=True)` collects results and individual exceptions.
- `asyncio.Semaphore` limits in-flight work.
- `asyncio.wait_for` applies a timeout to an awaitable.
