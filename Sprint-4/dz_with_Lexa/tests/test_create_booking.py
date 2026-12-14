import pytest

def test_create_booking(booker, booking_data):
    
    response = booker.create_booking(booking_data)

    assert response.status_code == 200
    assert response.json()['booking']['firstname'] == 'Jim'