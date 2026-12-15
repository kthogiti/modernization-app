"""Starter: transaction processing application entry point."""

import asyncio
import logging
from pathlib import Path

from file_reader import load_transactions
from processor import run_pipeline

BASE_DIR = Path(__file__).resolve().parent
INPUT_DIR = BASE_DIR / "input"
OUTPUT_FILE = BASE_DIR / "output" / "transaction_report.json"
LOG_DIR = BASE_DIR / "logs"


def configure_logging() -> None:
    # TODO 5A: Create logs directory and configure console + file logging.
    raise NotImplementedError


async def main() -> None:
    # TODO 5B: Configure logging, load transactions, call run_pipeline,
    # and print a concise summary with counts and report location.
    raise NotImplementedError


if __name__ == "__main__":
    asyncio.run(main())
