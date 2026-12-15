"""Batch-read JSON employee files and write consolidated output."""

import json
import logging
from pathlib import Path
from typing import Any

BASE_DIR = Path(__file__).resolve().parent
INPUT_DIR = BASE_DIR / "input"
OUTPUT_DIR = BASE_DIR / "output"


def configure_logging() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s %(levelname)s %(message)s",
        handlers=[
            logging.FileHandler(OUTPUT_DIR / "file_processing.log", encoding="utf-8"),
            logging.StreamHandler(),
        ],
    )


def read_employee_file(path: Path) -> list[dict[str, Any]]:
    """Read a JSON file containing a list of employee objects."""
    with path.open("r", encoding="utf-8") as file:
        data = json.load(file)

    if not isinstance(data, list):
        raise ValueError("Top-level JSON value must be a list")

    if not all(isinstance(item, dict) for item in data):
        raise ValueError("Every employee record must be a JSON object")

    return data


def process_files() -> tuple[list[dict[str, Any]], list[dict[str, str]]]:
    employees: list[dict[str, Any]] = []
    errors: list[dict[str, str]] = []

    if not INPUT_DIR.is_dir():
        raise FileNotFoundError(f"Input directory not found: {INPUT_DIR}")

    for path in sorted(INPUT_DIR.glob("*.json")):
        try:
            records = read_employee_file(path)
            for record in records:
                employees.append({
                    "employee_id": record.get("employee_id"),
                    "name": record.get("name"),
                    "department": record.get("department"),
                    "source_file": path.name,
                })
            logging.info("Processed %s (%d records)", path.name, len(records))
        except (json.JSONDecodeError, ValueError, OSError) as error:
            logging.exception("Could not process %s", path.name)
            errors.append({"file": path.name, "reason": str(error)})

    return employees, errors


def write_json(path: Path, data: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as file:
        json.dump(data, file, indent=4, ensure_ascii=False)


def main() -> None:
    configure_logging()
    try:
        employees, errors = process_files()
        write_json(OUTPUT_DIR / "employees_consolidated.json", employees)
        write_json(OUTPUT_DIR / "file_errors.json", errors)
        logging.info(
            "Finished. Employees=%d, file errors=%d",
            len(employees),
            len(errors),
        )
    except (FileNotFoundError, PermissionError) as error:
        logging.error("Batch processing could not start: %s", error)
        raise


if __name__ == "__main__":
    main()
