"""Starter: asynchronous bounded retry helper."""

import asyncio
from collections.abc import Awaitable, Callable
from typing import TypeVar

T = TypeVar("T")


async def retry_async(
    operation: Callable[[], Awaitable[T]],
    *,
    max_attempts: int = 3,
    base_delay: float = 0.1,
) -> T:
    # TODO 3:
    # Retry only ConnectionError and TimeoutError.
    # Use exponential backoff with jitter and asyncio.sleep.
    # Re-raise the final transient exception.
    # Never retry validation/business errors.
    raise NotImplementedError
