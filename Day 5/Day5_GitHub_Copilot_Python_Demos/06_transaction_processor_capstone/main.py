"""Entry point for the transaction processing capstone."""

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
    LOG_DIR.mkdir(parents=True, exist_ok=True)
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s %(levelname)s %(message)s",
        handlers=[
            logging.FileHandler(LOG_DIR / "transaction_processor.log", encoding="utf-8"),
            logging.StreamHandler(),
        ],
        force=True,
    )


async def main() -> None:
    configure_logging()
    transactions, rejected = load_transactions(INPUT_DIR)
    report = await run_pipeline(transactions, rejected, OUTPUT_FILE)

    print("\nProcessing summary")
    print("------------------")
    print(f"Total records:      {report['total_records']}")
    print(f"Successful records: {report['successful_records']}")
    print(f"Rejected records:   {report['rejected_records']}")
    print(f"Report:             {OUTPUT_FILE}")


if __name__ == "__main__":
    asyncio.run(main())
