def test_booking_by_id(client, booking_data):

    create_response = client.create_booking(booking_data).json()
    booking_id = create_response['bookingid']
    response = client.get_booking(booking_id).json()

    assert response['firstname'] == 'Anna'
    assert response['lastname'] == 'Petrova'
    assert response['totalprice'] == 150
    
