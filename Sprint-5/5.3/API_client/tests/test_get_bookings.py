def test_get_bookings(client):
    response = client.get_bookings()

    assert response.status_code == 200, response.text

    data = response.json()

    assert isinstance(data, list)
    for item in data:
        assert 'bookingid' in item