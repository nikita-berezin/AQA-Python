import requests

BASE_URL = "https://restful-booker.herokuapp.com"

response = requests.get(
    f"{BASE_URL}/booking",
    timeout=10,
)


def test_api_bookoing():
    assert response.status_code == 200
    assert isinstance(response.json(), list)
    for item in response.json():
        assert isinstance(item, dict)
        assert "bookingid" in item
        assert isinstance(item["bookingid"], int)
