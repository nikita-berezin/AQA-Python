import requests
from models import CreatedBooking

BASE_URL = "https://restful-booker.herokuapp.com"

def test_response_API(booking_valid_data):
    response = requests.post(f'{BASE_URL}/booking', json=booking_valid_data)

    assert response.status_code == 200

    data = CreatedBooking.model_validate(response.json())

    assert data.booking.firstname == booking_valid_data['firstname']
    assert data.booking.lastname == booking_valid_data['lastname']