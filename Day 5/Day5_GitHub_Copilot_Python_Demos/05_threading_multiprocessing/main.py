"""Compare sequential, thread-pool and process-pool execution."""

import time
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor

NUMBERS = [250_000, 300_000, 350_000, 400_000]
MAX_WORKERS = 4


def cpu_work(number: int) -> int:
    """A deterministic CPU-bound calculation."""
    return sum(value * value for value in range(number))


def measure(label: str, function) -> tuple[list[int], float]:
    start = time.perf_counter()
    results = function()
    elapsed = time.perf_counter() - start
    print(f"{label}: {elapsed:.3f} seconds")
    return results, elapsed


def main() -> None:
    sequential_results, sequential_time = measure(
        "Sequential",
        lambda: [cpu_work(number) for number in NUMBERS],
    )

    with ThreadPoolExecutor(max_workers=MAX_WORKERS) as executor:
        thread_results, thread_time = measure(
            "Thread pool",
            lambda: list(executor.map(cpu_work, NUMBERS)),
        )

    # The main guard is essential for safe process startup on Windows.
    with ProcessPoolExecutor(max_workers=MAX_WORKERS) as executor:
        process_results, process_time = measure(
            "Process pool",
            lambda: list(executor.map(cpu_work, NUMBERS)),
        )

    assert sequential_results == thread_results == process_results
    print("\nAll implementations returned identical results.")
    print(
        "Measured seconds:",
        {
            "sequential": round(sequential_time, 3),
            "threads": round(thread_time, 3),
            "processes": round(process_time, 3),
        },
    )


if __name__ == "__main__":
    main()
