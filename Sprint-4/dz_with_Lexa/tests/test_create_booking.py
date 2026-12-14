import pytest

def test_create_booking(booker, home_page):
    booking = booker.create_booking(home_page)['booking']
    assert booking["firstname"] == "Jim"
    assert booking["lastname"] == "Brown"
    assert booking["totalprice"] == 111
    assert booking["depositpaid"] == True
    assert booking["bookingdates"] == {
        "checkin": "2018-01-01",
        "checkout": "2019-01-01",
    }
    assert booking["additionalneeds"] == 'Breakfast'
