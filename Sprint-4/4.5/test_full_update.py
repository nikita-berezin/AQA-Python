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
        put_data = {
    'firstname': 'Olga',
    'lastname': 'Smirnova',
    'totalprice': 900,
    'depositpaid': False,
    'bookingdates': {
        'checkin': '2027-09-01',
        'checkout': '2027-09-07',
    },
    'additionalneeds': 'Dinner',
}
        put_response = requests.put(
            f'{BASE_URL}/booking/{booking_id}',
            json=put_data,
            headers=headers,
            timeout=10
        )
        
        # 1. PUT возвращает 200
        assert put_response.status_code == 200

        # --- ОТДЕЛЬНЫЙ GET: Проверяем сохранение данных ---
        get_response = requests.get(f'{BASE_URL}/booking/{booking_id}', timeout=10)
        assert get_response.status_code == 200
        
        final_data = get_response.json()
        
        assert final_data == put_data

    finally:
        # --- УДАЛЕНИЕ: Убираем за собой ---
        requests.delete(f'{BASE_URL}/booking/{booking_id}', headers=headers, timeout=10)