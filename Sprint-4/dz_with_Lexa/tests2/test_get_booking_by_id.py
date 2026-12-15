import pytest

def test_get_booking_by_id(booker, id_booking, booking_data):

    response = booker.get_booking_by_id(id_booking)

    assert response.status_code == 200
    assert response.json() == booking_data