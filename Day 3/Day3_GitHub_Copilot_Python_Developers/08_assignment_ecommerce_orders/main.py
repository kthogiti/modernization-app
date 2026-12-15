from decimal import Decimal
from order_service import Order, calculate_order

if __name__ == "__main__":
    order = Order("ORD-1001", "PREMIUM", Decimal("6000"), True)
    print(calculate_order(order))
