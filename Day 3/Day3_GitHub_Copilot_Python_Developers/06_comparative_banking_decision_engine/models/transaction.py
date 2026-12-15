from dataclasses import dataclass
from decimal import Decimal


@dataclass(frozen=True)
class Transaction:
    transaction_id: str
    source_account: str
    destination_account: str
    amount: Decimal
    currency: str
    transaction_type: str
