"""Concurrent transaction processing and safe report writing."""

import asyncio
import json
import logging
import os
import time
from pathlib import Path
from typing import Any

from models import Transaction
from retry import retry_async


async def downstream_process(transaction: Transaction) -> dict[str, Any]:
    """Simulate an idempotent downstream operation."""
    await asyncio.sleep(0.05)
    # Simulate one temporary outage for classroom demonstration.
    if transaction.transaction_id == "TXN1002" and not getattr(
        downstream_process, "_retried", False
    ):
        downstream_process._retried = True
        raise ConnectionError("Simulated temporary downstream outage")

    return {
        "transaction_id": transaction.transaction_id,
        "account_id": transaction.account_id,
        "amount": transaction.amount,
        "currency": transaction.currency,
        "status": transaction.status,
    }


async def process_one(
    transaction: Transaction,
    semaphore: asyncio.Semaphore,
) -> dict[str, Any]:
    async with semaphore:
        return await retry_async(lambda: downstream_process(transaction))


async def process_transactions(
    transactions: list[Transaction],
    *,
    max_concurrency: int = 3,
) -> tuple[list[dict[str, Any]], list[dict[str, str]]]:
    semaphore = asyncio.Semaphore(max_concurrency)
    tasks = [process_one(item, semaphore) for item in transactions]
    results = await asyncio.gather(*tasks, return_exceptions=True)

    successful: list[dict[str, Any]] = []
    failed: list[dict[str, str]] = []

    for transaction, result in zip(transactions, results):
        if isinstance(result, BaseException):
            failed.append({
                "transaction_id": transaction.transaction_id,
                "reason": str(result),
            })
        else:
            successful.append(result)

    return successful, failed


def write_report_atomically(path: Path, report: dict[str, Any]) -> None:
    """Write a temporary report and replace the destination after success."""
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary_path = path.with_suffix(path.suffix + ".tmp")

    try:
        with temporary_path.open("w", encoding="utf-8") as file:
            json.dump(report, file, indent=4, ensure_ascii=False)
            file.flush()
            os.fsync(file.fileno())
        temporary_path.replace(path)
    finally:
        if temporary_path.exists():
            temporary_path.unlink()


async def run_pipeline(
    transactions: list[Transaction],
    rejected_records: list[dict[str, str]],
    output_path: Path,
) -> dict[str, Any]:
    start = time.perf_counter()
    successful, processing_failures = await process_transactions(transactions)
    all_rejected = rejected_records + processing_failures

    report = {
        "total_records": len(transactions) + len(rejected_records),
        "successful_records": len(successful),
        "rejected_records": len(all_rejected),
        "transactions": successful,
        "rejected": all_rejected,
        "processing_duration_seconds": round(time.perf_counter() - start, 4),
    }

    write_report_atomically(output_path, report)
    logging.info(
        "Pipeline completed: total=%d successful=%d rejected=%d",
        report["total_records"],
        report["successful_records"],
        report["rejected_records"],
    )
    return report
