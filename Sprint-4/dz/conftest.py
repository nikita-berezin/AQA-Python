import pytest

import requests

BASE_URL = "https://restful-booker.herokuapp.com"


@pytest.fixture
def get_token():  # Получаем токен
    response = requests.post(
        f"{BASE_URL}/auth",
        json={"username": "admin", "password": "password123"},
    ).json()

    return response["token"]


@pytest.fixture
def create_booking(
    get_token,
):  # Создаём бронирование и после окончания тестов удаляем бронирование
    response = requests.post(
        f"{BASE_URL}/booking",
        json={
            "firstname": "Jim",
            "lastname": "Brown",
            "totalprice": 111,
            "depositpaid": True,
            "bookingdates": {"checkin": "2018-01-01", "checkout": "2019-01-01"},
            "additionalneeds": "Breakfast",
        },
    )

    data = response.json()
    yield data

    booking_id = data["bookingid"]
    headers = {"Cookie": f"token={get_token}"}
    requests.delete(
        f"{BASE_URL}/booking/{booking_id}",
        headers=headers,
    )
