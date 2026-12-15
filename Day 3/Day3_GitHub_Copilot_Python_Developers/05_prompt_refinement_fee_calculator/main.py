from decimal import Decimal
from fee_calculator import calculate_transaction_fee

if __name__ == "__main__":
    print(calculate_transaction_fee(Decimal("10000"), "DOMESTIC"))
    print(calculate_transaction_fee(Decimal("100000"), "INTERNATIONAL"))
