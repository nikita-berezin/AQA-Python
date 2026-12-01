import requests


BASE_URL = 'https://restful-booker.herokuapp.com'


def test_api_is_available():
    response = requests.get(
        f'{BASE_URL}/ping',
        timeout=15,
    )

    assert response.status_code == 201, response.text