import requests

BASE_URL = "https://restful-booker.herokuapp.com"


def test_create_new_booking():
    payload = {
        "firstname": "Timur",
        "lastname": "Karimov",
        "totalprice": 420,
        "depositpaid": True,
        "bookingdates": {
            "checkin": "2027-08-10",
            "checkout": "2027-08-15",
        },
        "additionalneeds": "Breakfast",
    }
    create_response = requests.post(
        f"{BASE_URL}/booking",
        json=payload,
        timeout=10,
    )
    assert create_response.status_code == 200
    create_data = create_response.json()
    assert isinstance(create_data["bookingid"], int)
    assert create_data["booking"] == payload
    booking_id = create_data["bookingid"]

    try:
        # --- 2. ЧТЕНИЕ ---
        get_response = requests.get(f"{BASE_URL}/booking/{booking_id}", timeout=10)
        assert get_response.status_code == 200

        get_data = get_response.json()
        assert get_data == payload  # Прочитанные данные совпадают

    finally:
        # --- 3. УДАЛЕНИЕ ---
        # Для удаления нужен токен авторизации, получаем его
        auth_response = requests.post(
            f"{BASE_URL}/auth",
            json={"username": "admin", "password": "password123"},
            timeout=10,
        )
        token = auth_response.json()["token"]

        headers = {"Cookie": f"token={token}"}
        delete_response = requests.delete(
            f"{BASE_URL}/booking/{booking_id}", headers=headers, timeout=10
        )
        assert (
            delete_response.status_code == 201
        )  # RESTful Booker возвращает 201 при удалении
