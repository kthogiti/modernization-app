"""Starter: exception handling, logging and retry policy."""

import logging
import random
import time
from collections.abc import Callable
from typing import TypeVar

T = TypeVar("T")


# TODO 1: Define InvalidAmountError (subclass ValueError) and
# RetryExhaustedError (subclass RuntimeError).


def configure_logging() -> None:
    # TODO 2: Configure INFO-level logging to application.log.
    raise NotImplementedError


def validate_amount(amount: float) -> None:
    # TODO 3: Reject amount <= 0 using InvalidAmountError.
    raise NotImplementedError


def retry(
    operation: Callable[[], T],
    *,
    max_attempts: int = 4,
    base_delay: float = 0.2,
    sleep: Callable[[float], None] = time.sleep,
    random_value: Callable[[], float] = random.random,
) -> T:
    # TODO 4: Implement bounded retry for ConnectionError and TimeoutError only.
    # Delay = base_delay * 2 ** (attempt - 1) + jitter.
    # Inject sleep and random_value so tests can be fast and deterministic.
    # Re-raise a controlled RetryExhaustedError after the final failed attempt.
    raise NotImplementedError


def simulated_service(failures_before_success: int) -> Callable[[], dict[str, str]]:
    # TODO 5: Return a closure that fails with ConnectionError for the
    # configured number of calls, then returns a success dictionary.
    raise NotImplementedError


def main() -> None:
    # TODO 6: Configure logging, validate a positive amount, invoke retry
    # around the simulated service, and display controlled failures.
    raise NotImplementedError


if __name__ == "__main__":
    main()
