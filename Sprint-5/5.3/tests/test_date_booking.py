from models import BookingDates
from datetime import date
import pytest


@pytest.mark.parametrize(
    "data, expected",
    [
        ({"checkin": "2027-06-10", "checkout": "2027-06-15"}, True),
        ({"checkin": "2027-06-10", "checkout": "2027-06-10"}, ValueError),
        ({"checkin": "2027-06-15", "checkout": "2027-06-10"}, ValueError),
    ],
)
def test_date_booking(data, expected):
    if expected is True:
        dates = BookingDates.model_validate(data)

        assert dates.checkin == date(2027, 6, 10)
        assert dates.checkout == date(2027, 6, 15)
    else:
        with pytest.raises(ValueError):
            BookingDates.model_validate(data)
