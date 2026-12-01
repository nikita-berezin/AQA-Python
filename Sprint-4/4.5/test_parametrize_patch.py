import requests

import pytest

BASE_URL = "https://restful-booker.herokuapp.com"


@pytest.mark.parametrize(
    "k",
    [{"firstname": "Maria"}, {"totalprice": 777}, {"depositpaid": False}],
    ids=["change_firstname", "change_price", "change_deposit"],
)
def test_parametrize_patch(k):
    # --- ПОДГОТОВКА: Создаем бронирование ---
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
    original_data = create_response.json()['booking']

    try:
        # Получаем токен для PATCH (изменение требует авторизации)
        auth_response = requests.post(
            f"{BASE_URL}/auth",
            json={"username": "admin", "password": "password123"},
            timeout=10,
        )
        token = auth_response.json()["token"]
        headers = {"Cookie": f"token={token}"}

        patch_response = requests.patch(
            f"{BASE_URL}/booking/{booking_id}", json=k, headers=headers, timeout=10
        )
        # 1. PATCH возвращает 200
        assert patch_response.status_code == 200

        get_response = requests.get(f"{BASE_URL}/booking/{booking_id}", timeout=10)
        assert get_response.status_code == 200
        final_data = get_response.json()

        # --- 5. ПРОВЕРКА: изменилось именно то поле, которое передали ---
        for key, value in k.items():
            assert final_data[key] == value

        # --- 6. ПРОВЕРКА: остальные поля сохранились ---
        # Проходим по всем ключам исходных данных
        for key, value in original_data.items():
            # Если ключ НЕ передавался в PATCH, он должен остаться прежним
            if key not in k:
                assert final_data[key] == value
                

    finally:
        # --- УДАЛЕНИЕ: Убираем за собой ---
        requests.delete(f"{BASE_URL}/booking/{booking_id}", headers=headers, timeout=10)
