from models import Customer
from pydantic import ValidationError
import pytest


@pytest.mark.parametrize(
    "data, expected",
    [
        (
            {
                "name": "Anna",
                "address": {
                    "city": "Kazan",
                    "street": "Central",
                },
            },
            True,
        ),
        (
            {
                "name": "Anna",
                "address": {
                    "city": "",
                    "street": "Central",
                },
            },
            ValidationError,
        ),
    ],
)
def test_book_valid_data(data, expected):
    if expected is True:
        customer = Customer.model_validate(data)

        assert customer.address.city == "Kazan"

    else:
        with pytest.raises(ValidationError):
            Customer.model_validate(data)
