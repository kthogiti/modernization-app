from decimal import Decimal
from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI(
    title="Payment Processing API",
    version="1.0.0",
    # TODO: Ask Copilot to add accurate API description metadata.
)


class PaymentRequest(BaseModel):
    # TODO: Ask Copilot to add field descriptions/examples matching constraints.
    reference: str = Field(min_length=1, max_length=40)
    amount: Decimal = Field(gt=0, max_digits=12, decimal_places=2)
    payment_type: str = Field(pattern="^(domestic|international)$")


class PaymentResponse(BaseModel):
    reference: str
    amount: Decimal
    payment_type: str
    fee: Decimal
    status: str


@app.get("/health")
def health():
    # TODO: Ask Copilot to add tag, summary and accurate description.
    return {"status": "healthy"}


@app.post("/payments", response_model=PaymentResponse, status_code=201)
def create_payment(request: PaymentRequest):
    # TODO: Ask Copilot to document actual success and validation responses.
    rates = {"domestic": Decimal("0.010"), "international": Decimal("0.025")}
    fee = max((request.amount * rates[request.payment_type]).quantize(Decimal("0.01")),
              Decimal("1.00"))
    return PaymentResponse(reference=request.reference.strip(), amount=request.amount,
                           payment_type=request.payment_type, fee=fee, status="ACCEPTED")
