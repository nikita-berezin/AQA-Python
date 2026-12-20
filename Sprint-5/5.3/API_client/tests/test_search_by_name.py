def test_find_bookings(client, booking_data):

    create_response = client.create_booking(booking_data).json()
    booking_id = create_response['bookingid']

    response = client.find_bookings(create_response['booking']['firstname']).json()

    booking_ids = [item['bookingid'] for item in response]
    assert booking_id in booking_ids
