def test_create_booking(api_client):
    payload = {"firstname": "Test", "lastname": "User", "totalprice": 100, "depositpaid": True, "bookingdates": {"checkin": "2027-01-01", "checkout": "2027-01-02"}}
    response = api_client.create_booking(payload)
    assert response.status_code == 200
    assert 'bookingid' in response.json()

def test_get_booking(api_client, created_booking):
    booking_id, expected_data = created_booking
    response = api_client.get_booking(booking_id)
    assert response.status_code == 200
    assert response.json() == expected_data

def test_partial_update_booking(api_client, created_booking):
    booking_id, original_data = created_booking
    patch_data = {"firstname": "Alex", "totalprice": 999}
    
    response = api_client.partial_update_booking(booking_id, patch_data)
    assert response.status_code == 200
    
    # Проверяем измененные поля
    updated_data = response.json()
    assert updated_data['firstname'] == "Alex"
    assert updated_data['totalprice'] == 999
    
    # Проверяем сохранность остальных полей
    for key, value in original_data.items():
        if key not in patch_data:
            assert updated_data[key] == value

def test_delete_booking(api_client, created_booking):
    booking_id, _ = created_booking
    response = api_client.delete_booking(booking_id)
    assert response.status_code == 201  # Особенность Restful Booker
    
    # Проверяем, что бронь удалена (GET возвращает 404)
    get_response = api_client.get_booking(booking_id)
    assert get_response.status_code == 404