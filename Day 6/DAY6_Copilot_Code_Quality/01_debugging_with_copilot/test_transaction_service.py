import pytest

from transaction_service import calculate_fee, process_transaction


# TODO: Ask Copilot to add tests for:
# - Regular and premium customers.
# - Each fee slab and its boundary values.
# - Zero and negative amounts.
# - Missing required fields.
# - Invalid customer types.
# - Expected exceptions after you add validation.
#
# Example test to get started:
def test_regular_fee_for_small_transaction():
    assert calculate_fee(1000, "REGULAR") == 50
