import pytest

def test_delete_booking(booker, id_booking, token):

    response = booker.delete_booking(id_booking, token)

    assert response.status_code == 201
    assert response.text == 'Created'