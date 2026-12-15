"""Starter: batch employee JSON file processor."""

import json
import logging
from pathlib import Path
from typing import Any

BASE_DIR = Path(__file__).resolve().parent
INPUT_DIR = BASE_DIR / "input"
OUTPUT_DIR = BASE_DIR / "output"


def configure_logging() -> None:
    # TODO 1: Create output directory and configure console + file logging.
    ...


def read_employee_file(path: Path) -> list[dict[str, Any]]:
    # TODO 2: Read JSON with UTF-8 and a context manager.
    # Validate top-level value is a list of dictionaries.
    # Raise a meaningful ValueError if the structure is invalid.
    raise NotImplementedError


def process_files() -> tuple[list[dict[str, Any]], list[dict[str, str]]]:
    # TODO 3: Verify input directory exists.
    # Discover *.json files using pathlib in sorted order.
    # Process each file independently; collect employee_id, name,
    # department and source_file.
    # Catch JSONDecodeError, OSError and ValueError per file.
    # Return (employees, errors).
    raise NotImplementedError


def write_json(path: Path, data: Any) -> None:
    # TODO 4: Create parent directories and write indented UTF-8 JSON.
    raise NotImplementedError


def main() -> None:
    # TODO 5: Configure logging, process files and write:
    # output/employees_consolidated.json and output/file_errors.json.
    # Log summary counts.
    raise NotImplementedError


if __name__ == "__main__":
    main()
