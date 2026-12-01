import pytest
from booking_client import BookingClient

BASE_URL = 'https://restful-booker.herokuapp.com'

@pytest.fixture(scope="session")
def api_client():
    """Создает клиент один раз на всю сессию и закрывает после"""
    client = BookingClient(BASE_URL)
    yield client
    client.close()

@pytest.fixture
def created_booking(api_client):
    """Создает бронирование перед тестом и удаляет его после"""
    # Для изменения/удаления нужен токен
    api_client.authenticate()
    
    payload = {
        "firstname": "Timur",
        "lastname": "Karimov",
        "totalprice": 420,
        "depositpaid": True,
        "bookingdates": {"checkin": "2027-08-10", "checkout": "2027-08-15"},
        "additionalneeds": "Breakfast"
    }
    
    response = api_client.create_booking(payload)
    booking_id = response.json()['bookingid']
    
    # Передаем тесту ID и исходные данные
    yield booking_id, payload
    
    # Teardown: удаляем бронь после теста
    api_client.delete_booking(booking_id)