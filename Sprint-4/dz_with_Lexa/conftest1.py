import pytest
import requests
from class_Booker import Booker

url = "https://restful-booker.herokuapp.com"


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
def put_updated_booking_data():
    return {
        "firstname": "James",
        "lastname": "Brown",
        "totalprice": 111,
        "depositpaid": True,
        "bookingdates": {"checkin": "2018-01-01", "checkout": "2019-01-01"},
        "additionalneeds": "Breakfast",
    }


@pytest.fixture
def patch_updated_booking_data():
    return {"firstname": "James", "lastname": "Brown"}


@pytest.fixture
def created_booking(booker, booking_data, token):
    response = booker.create_booking(booking_data)
    data = response.json()
    yield data
    booker.delete_booking(data['bookingid'], token)


@pytest.fixture
def token(booker):
    return booker.get_token("admin", "password123")
