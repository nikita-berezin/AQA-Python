import pytest

def test_delete_booking(booker, created_booking, token):
    booking_id = created_booking['bookingid']
    response = booker.delete_booking(booking_id, token)

    assert response.status_code == 201
    assert response.text == 'Created'