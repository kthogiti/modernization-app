def calculate_fee(amount, customer_type):
    if amount > 100000:
        fee = amount * 0.01
    elif amount > 50000:
        fee = amount * 0.02
    else:
        fee = amount * 0.05

    if customer_type == "PREMIUM":
        fee = fee * 0.5

    return fee


def process_transaction(transaction):
    amount = transaction["amount"]
    customer_type = transaction["customer_type"]
    fee = calculate_fee(amount, customer_type)
    final_amount = amount + fee

    return {
        "transaction_id": transaction["transaction_id"],
        "amount": amount,
        "fee": fee,
        "final_amount": final_amount
    }
