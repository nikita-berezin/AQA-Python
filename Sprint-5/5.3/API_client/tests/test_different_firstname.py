import pytest

@pytest.mark.parametrize('firstname', ["Anna", "Ivan", "Maria"])
def test_different_firstname(client, firstname):

    data = {
        "firstname": firstname,
        "lastname": "Petrova",
        "totalprice": 150,
        "depositpaid": True,
        "bookingdates": {
            "checkin": "2027-06-10",
            "checkout": "2027-06-15",
        },
        "additionalneeds": "Breakfast",
    }

    response = client.create_booking(data).json()
    assert response['booking']['firstname'] == firstname