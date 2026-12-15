import pytest

def test_patch_update_booking(booker, id_booking, token, patch_update_data):
    
    response = booker.patch_update_booking(id_booking, token, patch_update_data)

    assert response.status_code == 200
    assert response.json()['firstname'] == "James"
    assert response.json()['lastname'] == "Brown"
    assert response.json()['totalprice'] == 111
    assert response.json()['depositpaid'] is True
    assert response.json()['bookingdates'] == {"checkin": "2018-01-01", "checkout": "2019-01-01"}
    assert response.json()['additionalneeds'] == "Breakfast"

