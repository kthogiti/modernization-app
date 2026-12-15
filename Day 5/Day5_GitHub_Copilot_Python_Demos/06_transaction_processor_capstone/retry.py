"""Bounded retry helper for transient errors."""

import asyncio
import random
from collections.abc import Awaitable, Callable
from typing import TypeVar

T = TypeVar("T")


async def retry_async(
    operation: Callable[[], Awaitable[T]],
    *,
    max_attempts: int = 3,
    base_delay: float = 0.1,
) -> T:
    """Retry only transient connection and timeout failures."""
    for attempt in range(1, max_attempts + 1):
        try:
            return await operation()
        except (ConnectionError, TimeoutError):
            if attempt == max_attempts:
                raise
            delay = base_delay * (2 ** (attempt - 1))
            delay += random.uniform(0, base_delay)
            await asyncio.sleep(delay)

    raise RuntimeError("Retry loop exited unexpectedly")
