from decimal import Decimal
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Payment Fast Path – Review Exercise")


class PaymentIn(BaseModel):
    reference: str
    amount: float
    payment_type: str


@app.post("/payments")
def create_payment(payment: PaymentIn):
    # Training defects: weak validation, float arithmetic, unsupported types default.
    rate = 0.01 if payment.payment_type == "domestic" else 0.025
    fee = round(payment.amount * rate, 2)

    # Training defect: no required reference check and no positive amount check.
    # Training defect: response says ACCEPTED even for invalid business inputs.
    return {
        "reference": payment.reference,
        "amount": payment.amount,
        "fee": fee,
        "status": "ACCEPTED",
    }
