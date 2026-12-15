import pytest


def test_put_update_booking(booker, created_booking, token, put_updated_booking_data):

    booking_id = created_booking['bookingid'] 
    response = booker.put_update_booking(booking_id, token, put_updated_booking_data)

    assert response.status_code == 200
    assert response.json() == put_updated_booking_data


