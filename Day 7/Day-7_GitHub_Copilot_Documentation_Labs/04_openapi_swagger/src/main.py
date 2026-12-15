from decimal import Decimal
from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI(
    title="Payment Processing API",
    version="1.0.0",
    description="Teaching API for payment requests and fee calculation.",
    contact={"name": "API Support", "email": "api-support@example.com"},
)


class PaymentRequest(BaseModel):
    reference: str = Field(min_length=1, max_length=40, examples=["PAY-1001"])
    amount: Decimal = Field(gt=0, max_digits=12, decimal_places=2, examples=["1250.00"])
    payment_type: str = Field(pattern="^(domestic|international)$", examples=["domestic"])


class PaymentResponse(BaseModel):
    reference: str
    amount: Decimal
    payment_type: str
    fee: Decimal
    status: str


@app.get("/health", tags=["Operations"], summary="Check service health",
         description="Returns a simple liveness response.")
def health():
    return {"status": "healthy"}


@app.post("/payments", response_model=PaymentResponse, status_code=201,
          tags=["Payments"], summary="Create a payment",
          description="Validates a payment request and calculates the processing fee.",
          responses={422: {"description": "Request validation failed"}})
def create_payment(request: PaymentRequest):
    rates = {"domestic": Decimal("0.010"), "international": Decimal("0.025")}
    fee = max((request.amount * rates[request.payment_type]).quantize(Decimal("0.01")),
              Decimal("1.00"))
    return PaymentResponse(
        reference=request.reference.strip(),
        amount=request.amount,
        payment_type=request.payment_type,
        fee=fee,
        status="ACCEPTED",
    )
