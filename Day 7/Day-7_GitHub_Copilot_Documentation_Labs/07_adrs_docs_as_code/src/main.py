from decimal import Decimal
from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI(title="Docs-as-Code Payment API", version="1.0.0")


class PaymentRequest(BaseModel):
    reference: str = Field(min_length=1)
    amount: Decimal = Field(gt=0)
    payment_type: str = Field(pattern="^(domestic|international)$")


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.post("/payments")
def create_payment(request: PaymentRequest):
    rate = Decimal("0.010") if request.payment_type == "domestic" else Decimal("0.025")
    fee = max((request.amount * rate).quantize(Decimal("0.01")), Decimal("1.00"))
    return {
        "reference": request.reference,
        "amount": str(request.amount),
        "fee": str(fee),
        "status": "ACCEPTED",
    }
