# STARTER IMPLEMENTATION – intentionally monolithic for refactoring.
def process_payment(payment):
    if payment["amount"] <= 0:
        return "INVALID_AMOUNT"

    if payment["currency"] not in ["INR", "USD", "EUR"]:
        return "INVALID_CURRENCY"

    if payment["amount"] > 100000:
        fee = payment["amount"] * 0.02
    elif payment["amount"] > 50000:
        fee = payment["amount"] * 0.015
    else:
        fee = payment["amount"] * 0.01

    if payment["customer_type"] == "PREMIUM":
        fee = fee * 0.5

    total = payment["amount"] + fee

    if total > 150000:
        status = "REQUIRES_APPROVAL"
    else:
        status = "READY"

    message = (
        "Payment for customer "
        + payment["customer_id"]
        + " is "
        + status
    )

    return {
        "customer_id": payment["customer_id"],
        "amount": payment["amount"],
        "fee": fee,
        "total": total,
        "status": status,
        "message": message,
    }
