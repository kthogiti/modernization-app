"""Demonstrate custom exceptions, logging and bounded retry with backoff."""

import logging
import random
import time
from collections.abc import Callable
from typing import TypeVar

T = TypeVar("T")


class InvalidAmountError(ValueError):
    """Raised for a permanent business validation failure."""


class RetryExhaustedError(RuntimeError):
    """Raised when all retry attempts fail."""


def configure_logging() -> None:
    logging.basicConfig(
        filename="application.log",
        level=logging.INFO,
        format="%(asctime)s %(levelname)s %(message)s",
        force=True,
    )


def retry(
    operation: Callable[[], T],
    *,
    max_attempts: int = 4,
    base_delay: float = 0.2,
    sleep: Callable[[float], None] = time.sleep,
    random_value: Callable[[], float] = random.random,
) -> T:
    """Retry transient errors using exponential backoff with jitter."""
    if max_attempts < 1:
        raise ValueError("max_attempts must be at least 1")

    for attempt in range(1, max_attempts + 1):
        try:
            logging.info("Attempt %d of %d", attempt, max_attempts)
            return operation()
        except (ConnectionError, TimeoutError) as error:
            logging.warning("Transient failure on attempt %d: %s", attempt, error)
            if attempt == max_attempts:
                raise RetryExhaustedError(
                    f"Operation failed after {max_attempts} attempts"
                ) from error

            exponential_delay = base_delay * (2 ** (attempt - 1))
            jitter = random_value() * base_delay
            sleep(exponential_delay + jitter)

    raise RetryExhaustedError("Operation failed")


def validate_amount(amount: float) -> None:
    if amount <= 0:
        raise InvalidAmountError("Amount must be greater than zero")


def simulated_service(failures_before_success: int) -> Callable[[], dict[str, str]]:
    """Create a deterministic service simulation for classroom use."""
    state = {"attempts": 0}

    def call() -> dict[str, str]:
        state["attempts"] += 1
        print(f"Service call attempt {state['attempts']}")
        if state["attempts"] <= failures_before_success:
            raise ConnectionError("Simulated temporary service outage")
        return {"status": "success", "message": "Service response received"}

    return call


def main() -> None:
    configure_logging()
    try:
        validate_amount(125.0)
        result = retry(
            simulated_service(failures_before_success=2),
            max_attempts=4,
            base_delay=0.2,
        )
        print("Result:", result)
    except (InvalidAmountError, RetryExhaustedError) as error:
        logging.exception("Processing failed")
        print("Controlled failure:", error)


if __name__ == "__main__":
    main()
