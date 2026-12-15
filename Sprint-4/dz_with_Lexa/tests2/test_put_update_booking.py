import pytest

def test_put_update_booking(booker, id_booking, token, put_update_data):

    response = booker.put_update_booking(id_booking, token, put_update_data)

    assert response.status_code == 200
    assert response.json() == put_update_data