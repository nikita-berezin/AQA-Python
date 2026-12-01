import requests

BASE_URL = "https://restful-booker.herokuapp.com"


def test_partial_update_booking():
    # --- ПОДГОТОВКА: Создаем бронирование (данные из задания 2) ---
    payload = {
        "firstname": "Timur",
        "lastname": "Karimov",
        "totalprice": 420,
        "depositpaid": True,
        "bookingdates": {"checkin": "2027-08-10", "checkout": "2027-08-15"},
        "additionalneeds": "Breakfast",
    }

    # Создаем бронь
    create_response = requests.post(f"{BASE_URL}/booking", json=payload, timeout=10)
    assert create_response.status_code == 200
    booking_id = create_response.json()["bookingid"]

    try:
        # --- ОБНОВЛЕНИЕ: Частичное изменение через PATCH ---
        patch_data = {"firstname": "Unauthorized"}
        patch_response = requests.patch(
            f"{BASE_URL}/booking/{booking_id}", json=patch_data, timeout=10
        )

        # 1. PATCH возвращает 200
        assert patch_response.status_code == 403

        get_response = requests.get(
            f"{BASE_URL}/booking/{booking_id}",
            timeout=10,
        )
        assert get_response.status_code == 200
        assert get_response.json()["firstname"] == "Timur"

    finally:
        # --- 4. УДАЛЯЕМ С ДЕЙСТВИТЕЛЬНЫМ ТОКЕНОМ ---
        auth_response = requests.post(
            f"{BASE_URL}/auth",
            json={"username": "admin", "password": "password123"},
            timeout=10,
        )
        token = auth_response.json()['token']
        headers = {'Cookie': f'token={token}'}

        requests.delete(f'{BASE_URL}/booking/{booking_id}', headers=headers, timeout=10)
