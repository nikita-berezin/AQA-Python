import requests

BASE_URL = 'https://restful-booker.herokuapp.com'

def test_partial_update_booking():
    # --- ПОДГОТОВКА: Создаем бронирование (данные из задания 2) ---
    payload = {
        "firstname": "Timur",
        "lastname": "Karimov",
        "totalprice": 420,
        "depositpaid": True,
        "bookingdates": {
            "checkin": "2027-08-10",
            "checkout": "2027-08-15"
        },
        "additionalneeds": "Breakfast"
    }

    # Создаем бронь
    create_response = requests.post(f'{BASE_URL}/booking', json=payload, timeout=10)
    assert create_response.status_code == 200
    booking_id = create_response.json()['bookingid']

    try:
        # Получаем токен для PATCH (изменение требует авторизации)
        auth_response = requests.post(
            f'{BASE_URL}/auth',
            json={"username": "admin", "password": "password123"},
            timeout=10
        )
        token = auth_response.json()['token']
        headers = {'Cookie': f'token={token}'}

        # --- ОБНОВЛЕНИЕ: Частичное изменение через PATCH ---
        patch_data = {
            "firstname": "Alex",
            "totalprice": 600,
        }
        patch_response = requests.patch(
            f'{BASE_URL}/booking/{booking_id}',
            json=patch_data,
            headers=headers,
            timeout=10
        )
        
        # 1. PATCH возвращает 200
        assert patch_response.status_code == 200
        
        # Проверяем данные прямо из ответа на PATCH
        patched_booking = patch_response.json()
        assert patched_booking['firstname'] == "Alex"
        assert patched_booking['totalprice'] == 600
        assert patched_booking['lastname'] == "Karimov"  # Осталось прежним
        assert patched_booking['depositpaid'] is True     # Осталось прежним
        assert patched_booking['bookingdates'] == {
            "checkin": "2027-08-10",
            "checkout": "2027-08-15"
        }
        assert patched_booking['additionalneeds'] == "Breakfast"

        # --- ОТДЕЛЬНЫЙ GET: Проверяем сохранение данных ---
        get_response = requests.get(f'{BASE_URL}/booking/{booking_id}', timeout=10)
        assert get_response.status_code == 200
        
        final_data = get_response.json()
        
        # Проверяем, что изменилось ТОЛЬКО переданное в PATCH
        assert final_data['firstname'] == "Alex"
        assert final_data['totalprice'] == 600
        assert final_data['lastname'] == "Karimov"
        assert final_data['depositpaid'] is True
        assert final_data['bookingdates']['checkin'] == "2027-08-10"
        assert final_data['bookingdates']['checkout'] == "2027-08-15"
        assert final_data['additionalneeds'] == "Breakfast"

    finally:
        # --- УДАЛЕНИЕ: Убираем за собой ---
        requests.delete(f'{BASE_URL}/booking/{booking_id}', headers=headers, timeout=10)