from dataclasses import dataclass
from decimal import Decimal


@dataclass(frozen=True)
class Order:
    order_id: str
    customer_tier: str
    subtotal: Decimal
    items_available: bool


def calculate_order(order: Order) -> dict[str, Decimal | str]:
    if not order.order_id.strip():
        raise ValueError("Order ID is required")
    if not order.subtotal.is_finite() or order.subtotal <= 0:
        raise ValueError("Subtotal must be positive and finite")
    if order.customer_tier not in {"STANDARD", "PREMIUM"}:
        raise ValueError("Unsupported customer tier")
    if not order.items_available:
        return {
            "status": "REJECTED",
            "reason": "One or more items are unavailable",
            "discount": Decimal("0.00"),
            "shipping": Decimal("0.00"),
            "total": Decimal("0.00"),
        }

    discount_rate = Decimal("0.10") if order.customer_tier == "PREMIUM" else Decimal("0.00")
    discount = order.subtotal * discount_rate
    shipping = Decimal("0.00") if order.subtotal >= Decimal("5000") else Decimal("100.00")
    total = order.subtotal - discount + shipping
    return {
        "status": "READY",
        "reason": "Order calculated",
        "discount": discount.quantize(Decimal("0.01")),
        "shipping": shipping.quantize(Decimal("0.01")),
        "total": total.quantize(Decimal("0.01")),
    }
