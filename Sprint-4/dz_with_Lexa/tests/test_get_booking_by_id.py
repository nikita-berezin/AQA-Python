import pytest

def test_get_booking_by_id(booker, created_booking, booking_data):
    
    booking_id = created_booking['bookingid']
    response = booker.get_booking_by_id(booking_id)

    assert response.status_code == 200
    assert response.json() == booking_data