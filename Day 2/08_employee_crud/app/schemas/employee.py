from decimal import Decimal
from pydantic import BaseModel, ConfigDict, EmailStr, Field, field_validator


class EmployeeCreate(BaseModel):
    name: str = Field(min_length=2, max_length=100)
    email: EmailStr
    salary: Decimal = Field(gt=0, max_digits=12, decimal_places=2)
    department: str = Field(min_length=1, max_length=100)

    @field_validator("name", "department")
    @classmethod
    def strip_required_text(cls, value: str) -> str:
        value = value.strip()
        if not value:
            raise ValueError("Field cannot be blank")
        return value


class EmployeeUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=2, max_length=100)
    email: EmailStr | None = None
    salary: Decimal | None = Field(default=None, gt=0, max_digits=12, decimal_places=2)
    department: str | None = Field(default=None, min_length=1, max_length=100)
    active: bool | None = None

    @field_validator("name", "department")
    @classmethod
    def strip_optional_text(cls, value: str | None) -> str | None:
        if value is None:
            return value
        value = value.strip()
        if not value:
            raise ValueError("Field cannot be blank")
        return value


class EmployeeResponse(BaseModel):
    id: int
    name: str
    email: EmailStr
    salary: Decimal
    department: str
    active: bool

    model_config = ConfigDict(from_attributes=True)
