"""Starter: asynchronous employee lookup with concurrency control."""

import asyncio
import time
from typing import Any

MAX_CONCURRENT_REQUESTS = 3
FAIL_EMPLOYEE_IDS = {4}


async def fetch_employee(
    employee_id: int,
    semaphore: asyncio.Semaphore,
) -> dict[str, Any]:
    # TODO 1: Acquire semaphore, simulate I/O with asyncio.sleep,
    # raise ConnectionError for configured failing IDs, otherwise return
    # a dictionary with employee_id, name and status.
    raise NotImplementedError


async def main() -> None:
    employee_ids = list(range(1, 11))
    semaphore = asyncio.Semaphore(MAX_CONCURRENT_REQUESTS)
    start = time.perf_counter()

    # TODO 2: Create awaitables for all employee IDs and apply a timeout.
    # Use asyncio.gather with return_exceptions=True so individual failures
    # can be collected without losing successful responses.

    # TODO 3: Separate successful dictionaries from exceptions.
    # Print both groups and total elapsed time.
    raise NotImplementedError


if __name__ == "__main__":
    asyncio.run(main())
