import pytest
from class_Booker_third import Booker


@pytest.fixture
def booker():
    return Booker()


@pytest.fixture
def booking_data():
    return {
        "firstname": "Jim",
        "lastname": "Brown",
        "totalprice": 111,
        "depositpaid": True,
        "bookingdates": {"checkin": "2018-01-01", "checkout": "2019-01-01"},
        "additionalneeds": "Breakfast",
    }


@pytest.fixture
def put_booking_data():
    return {
        "firstname": "James",
        "lastname": "Brown",
        "totalprice": 111,
        "depositpaid": True,
        "bookingdates": {"checkin": "2018-01-01", "checkout": "2019-01-01"},
        "additionalneeds": "Breakfast",
    }


@pytest.fixture
def pacth_booking_data():
    return {"firstname": "James", "lastname": "Brown"}


@pytest.fixture
def token(booker):
    response = booker.get_token("admin", "password123").json()
    return response["token"]


@pytest.fixture
def created_booking(booker, booking_data, token):
    response = booker.create_booking(booking_data).json()
    yield response
    booker.delete_booking(response["bookingid"], token)


@pytest.fixture
def id_booking(created_booking):
    return created_booking["bookingid"]
