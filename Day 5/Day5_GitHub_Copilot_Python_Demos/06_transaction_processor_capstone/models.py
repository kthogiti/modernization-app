"""Transaction data contract."""

from pydantic import BaseModel, Field, field_validator


class Transaction(BaseModel):
    transaction_id: str = Field(min_length=1)
    account_id: str = Field(min_length=1)
    amount: float = Field(gt=0)
    currency: str
    status: str

    @field_validator("transaction_id", "account_id")
    @classmethod
    def strip_identifiers(cls, value: str) -> str:
        cleaned = value.strip()
        if not cleaned:
            raise ValueError("Identifier cannot be blank")
        return cleaned

    @field_validator("currency")
    @classmethod
    def validate_currency(cls, value: str) -> str:
        cleaned = value.strip().upper()
        if len(cleaned) != 3 or not cleaned.isalpha():
            raise ValueError("Currency must contain exactly three letters")
        return cleaned

    @field_validator("status")
    @classmethod
    def validate_status(cls, value: str) -> str:
        cleaned = value.strip().upper()
        allowed = {"COMPLETED", "PENDING", "FAILED"}
        if cleaned not in allowed:
            raise ValueError(f"Status must be one of {sorted(allowed)}")
        return cleaned
