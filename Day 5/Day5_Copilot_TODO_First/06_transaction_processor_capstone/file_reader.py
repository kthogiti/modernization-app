"""Starter: read transaction files and validate individual records."""

import json
from pathlib import Path
from typing import Any

from pydantic import ValidationError

from models import Transaction


def load_transactions(
    input_dir: Path,
) -> tuple[list[Transaction], list[dict[str, str]]]:
    # TODO 2:
    # - Verify input_dir exists.
    # - Discover *.json files in sorted order.
    # - Read each file with UTF-8 and a context manager.
    # - Require a top-level list.
    # - Validate each object with Transaction.model_validate().
    # - Return valid Transaction objects and rejected records with
    #   source_file, transaction_id and reason.
    # - A malformed file/record must not stop other files/records.
    raise NotImplementedError
