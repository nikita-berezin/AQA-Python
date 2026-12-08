import pytest
import requests

BASE_URL = "https://restful-booker.herokuapp.com"


def test_create_booking(create_booking):  # Тест создания бронирования
    assert create_booking["booking"]["firstname"] == "Jim"
    assert create_booking["booking"]["lastname"] == "Brown"


def test_get_booking_id(create_booking):  # Тест получения бронирования по id
    booking_id = create_booking["bookingid"]
    response = requests.get(f"{BASE_URL}/booking/{booking_id}")
    assert response.status_code == 200


def test_filter_by_name(create_booking):  # Тест фильтрация по имени
    booking_id = create_booking["bookingid"]
    response = requests.get(
        f"{BASE_URL}/booking", params={"firstname": "Jim", "lastname": "Brown"}
    )
    assert response.status_code == 200
    data = response.json()
    assert len(data) > 0
    booking_ids = [item["bookingid"] for item in data]
    assert booking_id in booking_ids


def test_full_update(create_booking, get_token):  # Тест полного обновления данных
    booking_id = create_booking["bookingid"]
    headers = {"Cookie": f"token={get_token}"}
    response = requests.put(
        f"{BASE_URL}/booking/{booking_id}",
        headers=headers,
        json={
            "firstname": "James",
            "lastname": "Cameron",
            "totalprice": 100,
            "depositpaid": True,
            "bookingdates": {"checkin": "2019-01-01", "checkout": "2020-01-01"},
            "additionalneeds": "Breakfast",
        },
    ).json()
    assert response["firstname"] == "James"
    assert response["lastname"] == "Cameron"
    assert response["totalprice"] == 100
    assert response["bookingdates"]["checkin"] == "2019-01-01"
    assert response["bookingdates"]["checkout"] == "2020-01-01"


def test_part_update(create_booking, get_token):  # Тест частичного обновления данных
    booking_id = create_booking["bookingid"]
    headers = {"Cookie": f"token={get_token}"}
    response = requests.patch(
        f"{BASE_URL}/booking/{booking_id}",
        headers=headers,
        json={
            "firstname": "James",
            "lastname": "Cameron",
        },
    ).json()
    assert response["firstname"] == "James"
    assert response["lastname"] == "Cameron"
    assert response["totalprice"] == 111
    assert response["bookingdates"]["checkin"] == "2018-01-01"
    assert response["bookingdates"]["checkout"] == "2019-01-01"


def test_delete_booking(create_booking, get_token):  # Тест удаления бронирования
    booking_id = create_booking["bookingid"]
    headers = {"Cookie": f"token={get_token}"}
    response = requests.delete(
        f"{BASE_URL}/booking/{booking_id}",
        headers=headers,
    )
    assert response.status_code == 201
    get_response = requests.get(f'{BASE_URL}/booking/{booking_id}')
    assert get_response.status_code == 404

def test_update_without_token(create_booking):  # Тест изменение бронирования без авторизации
    booking_id = create_booking["bookingid"]
    response = requests.patch(
        f"{BASE_URL}/booking/{booking_id}",
        json={
            "firstname": "James",
            "lastname": "Cameron",
        },
    )
    assert response.status_code == 403
