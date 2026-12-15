import json
import sys
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_DIR))

import pytest

from file_reader import load_transactions
from models import Transaction
from processor import process_transactions, write_report_atomically


def test_transaction_contract_rejects_negative_amount():
    with pytest.raises(ValueError):
        Transaction(
            transaction_id="TX1",
            account_id="ACC1",
            amount=-1,
            currency="INR",
            status="COMPLETED",
        )


def test_load_transactions_separates_invalid_records(tmp_path: Path):
    input_dir = tmp_path / "input"
    input_dir.mkdir()
    (input_dir / "records.json").write_text(
        json.dumps([
            {
                "transaction_id": "TX1",
                "account_id": "ACC1",
                "amount": 10,
                "currency": "INR",
                "status": "COMPLETED",
            },
            {
                "transaction_id": "TX2",
                "account_id": "ACC2",
                "amount": -10,
                "currency": "INR",
                "status": "COMPLETED",
            },
        ]),
        encoding="utf-8",
    )

    valid, rejected = load_transactions(input_dir)
    assert len(valid) == 1
    assert len(rejected) == 1
    assert rejected[0]["transaction_id"] == "TX2"


@pytest.mark.asyncio
async def test_process_transactions_returns_success():
    transaction = Transaction(
        transaction_id="TX9",
        account_id="ACC9",
        amount=99,
        currency="INR",
        status="PENDING",
    )
    successful, failed = await process_transactions([transaction])
    assert len(successful) == 1
    assert failed == []


def test_atomic_report_write(tmp_path: Path):
    destination = tmp_path / "out" / "report.json"
    write_report_atomically(destination, {"total": 1})
    assert json.loads(destination.read_text(encoding="utf-8")) == {"total": 1}
    assert not destination.with_suffix(".json.tmp").exists()
