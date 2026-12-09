import re
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field, field_validator

ALLOWED_STATUSES = {"new", "paid", "shipped", "cancelled"}
EMAIL_PATTERN = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


class Order(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)

    customer_email: str
    amount: float = Field(ge=0)
    status: Literal["new", "paid", "shipped", "cancelled"]

    @field_validator("customer_email")
    @classmethod
    def validate_email(cls, value: str) -> str:
        if not EMAIL_PATTERN.fullmatch(value):
            raise ValueError("invalid email format")
        return value

    @field_validator("status")
    @classmethod
    def validate_status(cls, value: str) -> str:
        if value not in ALLOWED_STATUSES:
            raise ValueError("unsupported order status")
        return value
