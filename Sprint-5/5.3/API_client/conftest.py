import pytest

from api_client import BookingClient


@pytest.fixture
def client():
    api_client = BookingClient(base_url="https://restful-booker.herokuapp.com")

    yield api_client

    api_client.close()


@pytest.fixture
def booking_data():
    return {
        "firstname": "Anna",
        "lastname": "Petrova",
        "totalprice": 150,
        "depositpaid": True,
        "bookingdates": {
            "checkin": "2027-06-10",
            "checkout": "2027-06-15",
        },
        "additionalneeds": "Breakfast",
    }
