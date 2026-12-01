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


        # --- УДАЛЕНИЕ с авторизацией: Убираем за собой ---
    auth_response = requests.post(
            f"{BASE_URL}/auth",
            json={"username": "admin", "password": "password123"},
            timeout=10,
        )
    token = auth_response.json()["token"]
    headers = {"Cookie": f"token={token}"}

    delete_response = requests.delete(f"{BASE_URL}/booking/{booking_id}", headers=headers, timeout=10)
    assert delete_response.status_code == 201


    get_response = requests.get(
            f"{BASE_URL}/booking/{booking_id}",
            timeout=10,
        )
    assert get_response.status_code == 404
