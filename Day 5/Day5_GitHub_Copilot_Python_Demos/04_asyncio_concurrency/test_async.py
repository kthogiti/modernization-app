import asyncio
import importlib.util
from pathlib import Path

import pytest

MODULE_PATH = Path(__file__).with_name("main.py")
SPEC = importlib.util.spec_from_file_location("asyncio_demo_main", MODULE_PATH)
module = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(module)
fetch_employee = module.fetch_employee


@pytest.mark.asyncio
async def test_fetch_employee_success():
    result = await fetch_employee(1, asyncio.Semaphore(1))
    assert result["employee_id"] == 1
    assert result["status"] == "SUCCESS"


@pytest.mark.asyncio
async def test_fetch_employee_failure():
    with pytest.raises(ConnectionError):
        await fetch_employee(4, asyncio.Semaphore(1))
