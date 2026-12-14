import pytest
import requests

def test_get_booking_id(booker, home_page):
    booking_id = booker.create_booking(home_page)['bookingid']
    assert bookingid
