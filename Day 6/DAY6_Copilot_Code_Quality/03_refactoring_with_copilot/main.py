from payment_processor import process_payment

sample = {
    "customer_id": "C100",
    "amount": 75000,
    "currency": "INR",
    "customer_type": "PREMIUM",
}

print(process_payment(sample))
