"""Starter: compare sequential, threaded and process-pool execution."""

import time
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor

NUMBERS = [250_000, 300_000, 350_000, 400_000]
MAX_WORKERS = 4


def cpu_work(number: int) -> int:
    # TODO 1: Implement a deterministic CPU-bound calculation.
    raise NotImplementedError


def measure(label: str, operation):
    # TODO 2: Measure operation duration using time.perf_counter().
    # Return (results, elapsed_seconds) and print the duration.
    raise NotImplementedError


def main() -> None:
    # TODO 3: Run cpu_work sequentially for NUMBERS.
    # TODO 4: Run the same work with ThreadPoolExecutor.
    # TODO 5: Run the same work with ProcessPoolExecutor.
    # Use MAX_WORKERS for both pools.
    # Assert all three result lists are identical.
    # Print a comparison table/dictionary of measured durations.
    raise NotImplementedError


if __name__ == "__main__":
    # TODO 6: Keep process startup protected by this main guard.
    main()
