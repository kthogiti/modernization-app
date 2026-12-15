"""Async employee lookup demo with a concurrency limit and failure isolation."""

import asyncio
import time
from typing import Any

MAX_CONCURRENT_REQUESTS = 3
FAIL_EMPLOYEE_IDS = {4}


async def fetch_employee(
    employee_id: int,
    semaphore: asyncio.Semaphore,
) -> dict[str, Any]:
    """Simulate an I/O-bound API lookup."""
    async with semaphore:
        print(f"Starting employee {employee_id}")
        await asyncio.sleep(1)

        if employee_id in FAIL_EMPLOYEE_IDS:
            raise ConnectionError(f"Simulated API failure for employee {employee_id}")

        print(f"Completed employee {employee_id}")
        return {
            "employee_id": employee_id,
            "name": f"Employee {employee_id}",
            "status": "SUCCESS",
        }


async def main() -> None:
    employee_ids = list(range(1, 11))
    semaphore = asyncio.Semaphore(MAX_CONCURRENT_REQUESTS)
    start = time.perf_counter()

    tasks = [
        asyncio.wait_for(fetch_employee(employee_id, semaphore), timeout=3)
        for employee_id in employee_ids
    ]

    results = await asyncio.gather(*tasks, return_exceptions=True)

    successful: list[dict[str, Any]] = []
    failed: list[dict[str, str | int]] = []

    for employee_id, result in zip(employee_ids, results):
        if isinstance(result, BaseException):
            failed.append({
                "employee_id": employee_id,
                "error": str(result),
            })
        else:
            successful.append(result)

    print("\nSuccessful results:")
    for record in successful:
        print(record)

    print("\nFailed results:")
    for record in failed:
        print(record)

    print(f"\nSuccessful={len(successful)}, Failed={len(failed)}")
    print(f"Elapsed seconds: {time.perf_counter() - start:.2f}")


if __name__ == "__main__":
    asyncio.run(main())
