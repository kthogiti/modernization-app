from decimal import Decimal
import pytest
from services.risk_engine import classify_risk
from services.approval_engine import determine_decision


@pytest.mark.parametrize(
    ("amount", "risk"),
    [
        ("10000", "LOW"),
        ("10000.01", "MEDIUM"),
        ("100000", "MEDIUM"),
        ("100000.01", "HIGH"),
        ("500000", "HIGH"),
        ("500000.01", "CRITICAL"),
    ],
)
def test_risk_boundaries(amount, risk):
    assert classify_risk(Decimal(amount)) == risk


def test_high_requires_manager_approval():
    assert determine_decision(Decimal("250000"), "DOMESTIC", "HIGH") == "PENDING_APPROVAL"


def test_critical_requires_enhanced_review():
    assert determine_decision(Decimal("600000"), "DOMESTIC", "CRITICAL") == "ENHANCED_REVIEW"


def test_international_above_100k_requires_approval():
    assert determine_decision(Decimal("150000"), "INTERNATIONAL", "HIGH") == "PENDING_APPROVAL"
