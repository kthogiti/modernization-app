"""Read transaction JSON files and validate individual records."""

import json
from pathlib import Path
from typing import Any

from pydantic import ValidationError

from models import Transaction


def load_transactions(input_dir: Path) -> tuple[list[Transaction], list[dict[str, str]]]:
    valid: list[Transaction] = []
    rejected: list[dict[str, str]] = []

    if not input_dir.is_dir():
        raise FileNotFoundError(f"Input directory not found: {input_dir}")

    for path in sorted(input_dir.glob("*.json")):
        try:
            with path.open("r", encoding="utf-8") as file:
                records: Any = json.load(file)
        except (json.JSONDecodeError, OSError) as error:
            rejected.append({
                "source_file": path.name,
                "transaction_id": "UNKNOWN",
                "reason": f"File could not be read: {error}",
            })
            continue

        if not isinstance(records, list):
            rejected.append({
                "source_file": path.name,
                "transaction_id": "UNKNOWN",
                "reason": "Top-level JSON value must be a list",
            })
            continue

        for index, record in enumerate(records):
            if not isinstance(record, dict):
                rejected.append({
                    "source_file": path.name,
                    "transaction_id": f"ROW_{index + 1}",
                    "reason": "Transaction record must be a JSON object",
                })
                continue

            transaction_id = str(record.get("transaction_id", f"ROW_{index + 1}"))
            try:
                transaction = Transaction.model_validate(record)
                valid.append(transaction)
            except ValidationError as error:
                rejected.append({
                    "source_file": path.name,
                    "transaction_id": transaction_id,
                    "reason": error.errors()[0]["msg"],
                })

    return valid, rejected
