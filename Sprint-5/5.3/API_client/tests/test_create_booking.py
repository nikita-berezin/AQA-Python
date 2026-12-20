booking_data = {
        "firstname": "Ivan",
        "lastname": "Sidorov",
        "totalprice": 300,
        "depositpaid": False,
        "bookingdates": {
            "checkin": "2027-07-01",
            "checkout": "2027-07-05",
        },
        "additionalneeds": "Breakfast",
    }

def test_create_booking(client):
    response = client.create_booking(booking_data)
    assert response.status_code == 200, response.text
    data = response.json()
    assert isinstance(data['bookingid'], int)
    assert data['booking'] == booking_data