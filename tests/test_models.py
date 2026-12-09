import pytest
from pydantic import ValidationError

from models import Order


def test_valid_order() -> None:
    order = Order(
        customer_email="customer@example.com",
        amount=125.50,
        status="new",
    )

    assert order.model_dump() == {
        "customer_email": "customer@example.com",
        "amount": 125.50,
        "status": "new",
    }


@pytest.mark.parametrize(
    ("field", "value"),
    [
        ("customer_email", "invalid-email"),
        ("amount", -1),
        ("status", "unknown"),
    ],
)
def test_invalid_order_fields(field: str, value: object) -> None:
    data = {
        "customer_email": "customer@example.com",
        "amount": 125.50,
        "status": "new",
    }
    data[field] = value

    with pytest.raises(ValidationError):
        Order.model_validate(data)


def test_extra_fields_are_rejected() -> None:
    with pytest.raises(ValidationError):
        Order.model_validate(
            {
                "customer_email": "customer@example.com",
                "amount": 125.50,
                "status": "paid",
                "unexpected": True,
            }
        )
