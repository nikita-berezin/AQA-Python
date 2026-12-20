from models import Book
import pytest


@pytest.fixture
def book_valid_data():
    return {"title": "Python Basics", "author": "Alex", "pages": 200}


@pytest.fixture
def booking_valid_data():
    return {
        "firstname": "Anna",
        "lastname": "Petrova",
        "totalprice": 150,
        "depositpaid": True,
        "bookingdates": {
            "checkin": "2027-06-10",
            "checkout": "2027-06-15",
        },
    }


@pytest.fixture
def customer_data_valid():
    return {
        "name": "Anna",
        "address": {
            "city": "Kazan",
            "street": "Central",
        },
    }


@pytest.fixture
def customer_data_empty_city():
    return {
        "name": "Anna",
        "address": {
            "city": "",
            "street": "Central",
        },
    }


# @pytest.fixture
# def book_empty_title_data():
#     return {"title": "", "author": "Alex", "pages": 200}

# @pytest.fixture
# def book_zero_pages_data():
#     return {"title": "Python Basics", "author": "Alex", "pages": 0}
