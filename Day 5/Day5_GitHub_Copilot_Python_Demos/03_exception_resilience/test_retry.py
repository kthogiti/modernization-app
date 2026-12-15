import importlib.util
from pathlib import Path

import pytest

MODULE_PATH = Path(__file__).with_name("main.py")
SPEC = importlib.util.spec_from_file_location("resilience_demo_main", MODULE_PATH)
module = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(module)

InvalidAmountError = module.InvalidAmountError
RetryExhaustedError = module.RetryExhaustedError
retry = module.retry
validate_amount = module.validate_amount


def test_retry_succeeds_after_transient_failures():
    state = {"calls": 0}
    delays = []

    def operation():
        state["calls"] += 1
        if state["calls"] < 3:
            raise ConnectionError("temporary")
        return "ok"

    result = retry(
        operation,
        max_attempts=3,
        sleep=delays.append,
        random_value=lambda: 0,
    )

    assert result == "ok"
    assert state["calls"] == 3
    assert delays == [0.2, 0.4]


def test_retry_exhaustion():
    def operation():
        raise TimeoutError("still unavailable")

    with pytest.raises(RetryExhaustedError):
        retry(operation, max_attempts=2, sleep=lambda _: None)


def test_permanent_value_error_is_not_retried():
    state = {"calls": 0}

    def operation():
        state["calls"] += 1
        raise ValueError("invalid input")

    with pytest.raises(ValueError):
        retry(operation, max_attempts=5, sleep=lambda _: None)

    assert state["calls"] == 1


def test_invalid_amount():
    with pytest.raises(InvalidAmountError):
        validate_amount(-1)
