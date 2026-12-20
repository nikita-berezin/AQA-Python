def test_get_bookings(client):
    response = client.get_bookings()

    assert response.status_code == 200, response.text
    assert isinstance(response.json(), list)

def test_create_and_get_booking(client, booking_data):
    create_response = client.create_booking(booking_data)

    assert create_response.status_code == 200, create_response.text

    created = create_response.json()
    booking_id = created["bookingid"]

    assert created["booking"] == booking_data

    get_response = client.get_booking(booking_id)

    assert get_response.status_code == 200, get_response.text
    assert get_response.json() == booking_data